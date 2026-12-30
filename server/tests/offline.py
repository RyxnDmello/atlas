"""Run deterministic regressions with fake settings and process-level I/O guards."""
import os
import sys
import json
import socket
import platform
import unittest
import argparse
import importlib.util
from pathlib import Path
import importlib.metadata
from unittest.mock import patch
from dotenv import dotenv_values
from contextlib import contextmanager


SERVER = Path(__file__).resolve().parents[1]
_active = 0
_listeners: set[tuple[str, int]] = set()
_owners: dict[socket.socket, tuple[str, int]] = {}


def audit(event, args):
    """Deny external connections, child processes and disk databases while guarded."""
    if not _active:
        return
    if event == 'socket.connect':
        address = args[1]
        if not isinstance(address, tuple) or address[:2] not in _listeners:
            raise RuntimeError(
                'Offline regression blocked an unregistered network target')
    if event == 'socket.getaddrinfo' and args[0] not in {'127.0.0.1', 'localhost', '::1'}:
        raise RuntimeError(
            'Offline regression blocked external name resolution')
    if event == 'socket.bind' and (not isinstance(args[1], tuple) or args[1][:2] != ('127.0.0.1', 0)):
        raise RuntimeError(
            'Offline regression requires ephemeral loopback listeners')
    if event in {'subprocess.Popen', 'os.system', 'os.posix_spawn'}:
        raise RuntimeError('Offline regression blocked a child process')
    if event == 'sqlite3.connect' and args[0] != ':memory:':
        raise RuntimeError(
            'Offline regression requires an in-memory SQLite database')


sys.addaudithook(audit)


@contextmanager
def guarded():
    """Allow only loopback listeners created by this process for native SSE tests."""
    global _active
    original = socket.socket.listen
    original_close = socket.socket.close

    def listen(sock, *args, **kwargs):
        result = original(sock, *args, **kwargs)
        address = sock.getsockname()
        if isinstance(address, tuple) and address[0] == '127.0.0.1' and address[1] > 0:
            _listeners.add(address[:2])
            _owners[sock] = address[:2]

        return result

    def close(sock):
        address = _owners.pop(sock, None)
        if address is not None:
            _listeners.discard(address)

        return original_close(sock)

    _active += 1
    try:
        with patch.object(socket.socket, 'listen', listen), patch.object(socket.socket, 'close', close):
            yield
    finally:
        _active -= 1
        if not _active:
            _listeners.clear()
            _owners.clear()


def configure():
    """Load the complete fake fixture before any app import; suppress private dotenv."""
    values = dotenv_values(SERVER / '.env.test')
    template = dotenv_values(SERVER / '.env.example')
    if set(values) != set(template) or any(value is None or not value.strip() for value in values.values()):
        raise RuntimeError('Complete fake .env.test settings are required')
    if values.get('POSTGRES_DB') != 'atlas_test' or values.get('POSTGRES_PASSWORD') != 'fake-test-password':
        raise RuntimeError('Expected the documented fake test fixture')
    os.environ.update(
        {name: value for name, value in values.items() if value is not None})
    os.environ.update(HF_HUB_OFFLINE='1', TRANSFORMERS_OFFLINE='1',
                      HF_DATASETS_OFFLINE='1', PYTHON_DOTENV_DISABLED='1')


def packages(expected, prefix: Path):
    """Reject production package changes or shadows in a packaged test interpreter."""
    for name, version in expected.items():
        distribution = importlib.metadata.distribution(name)
        if distribution.version != version or not Path(str(distribution.locate_file(''))).resolve().is_relative_to(prefix.resolve()):
            raise RuntimeError(
                'Production package version/path mismatch: ' + name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report', type=Path, required=True)
    parser.add_argument('--production-inventory', type=Path)
    parser.add_argument('--production-prefix', type=Path)
    parser.add_argument('--packaged', action='store_true')
    parser.add_argument('modules', nargs='*')
    args = parser.parse_args()
    if args.report.exists():
        parser.error('Report path must be fresh')
    selected = (SERVER / '.python-version').read_text(encoding='utf-8').strip()
    if sys.version.split()[0] != selected:
        raise RuntimeError('Interpreter does not match .python-version')
    configure()
    if args.packaged:
        os.environ['ATLAS_TEST_ENV_FILE'] = str(SERVER / '.env.test')
    if bool(args.production_inventory) != bool(args.production_prefix):
        parser.error(
            'Production inventory and prefix must be provided together')
    if args.production_inventory:
        packages(json.loads(args.production_inventory.read_text(
            encoding='utf-8')), args.production_prefix)
    names = args.modules or [
        'tests.' + path.stem for path in sorted((SERVER / 'tests').glob('test_*.py'))
        if int(path.name.split('_')[1]) == 1 or int(path.name.split('_')[1]) >= 6]
    platform.uname()
    platform.platform()
    platform.processor()
    with guarded():
        import app
        if Path(app.__file__).resolve().parent != SERVER / 'app':
            raise RuntimeError('Application import is shadowed')
        suites = []
        for name in names:
            if name.endswith('.py'):
                file = Path(name).resolve()
                if not file.is_relative_to(SERVER):
                    raise RuntimeError(
                        'Test input is outside the reviewed server tree')
                spec = importlib.util.spec_from_file_location(
                    'atlas_test_' + file.stem, file)
                if spec is None or spec.loader is None:
                    raise RuntimeError('Cannot load reviewed test input')
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)
                suites.append(
                    unittest.defaultTestLoader.loadTestsFromModule(module))
            else:
                suites.append(
                    unittest.defaultTestLoader.loadTestsFromName(name))
        suite = unittest.TestSuite(suites)
        result = unittest.TextTestRunner(verbosity=2).run(suite)
    if args.production_inventory:
        packages(json.loads(args.production_inventory.read_text(
            encoding='utf-8')), args.production_prefix)
    report = dict(python=sys.version, executable=sys.executable, modules=names,
                  exclusions=['test_02–05: real extraction/models',
                              'tests.run: real startup'],
                  tests=result.testsRun, failures=len(result.failures), errors=len(result.errors),
                  skipped=len(result.skipped), successful=result.wasSuccessful())
    with args.report.open('x', encoding='utf-8') as stream:
        json.dump(report, stream, indent=2)
    return 0 if result.wasSuccessful() else 1


if __name__ == '__main__':
    raise SystemExit(main())
