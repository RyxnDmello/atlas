"""Strict audit of actual PostgreSQL JSON representations; no telemetry coercion."""
from datetime import datetime


def validate(view):
    assert type(view) is dict and set(view) == {'at', 'sessions', 'locks'}

    def timestamp(value, nullable=False):
        if nullable and value is None:
            return
        assert type(value) is str and datetime.fromisoformat(
            value).tzinfo is not None
    timestamp(view['at'])
    assert type(view['sessions']) is list and type(view['locks']) is list
    pids = []
    for row in view['sessions']:
        assert type(row['pid']) is int and row['pid'] > 0
        pids.append(row['pid'])
        for name in ('backend_start', 'query_start'):
            timestamp(row[name])
        timestamp(row['xact_start'], True)
        assert row['backend_xid'] is None or type(
            row['backend_xid']) is str and row['backend_xid'].isdecimal()
        for name in ('query', 'state'):
            assert type(row[name]) is str
        for name in ('wait_event_type', 'wait_event'):
            assert row[name] is None or type(row[name]) is str
        assert type(row['blockers']) is list and all(
            type(pid) is int and pid >= 0 for pid in row['blockers'])
    assert len(pids) == len(set(pids)), 'Duplicate backend identities'
    for row in view['locks']:
        assert type(row['pid']) is int and row['pid'] in pids
        for name in ('relation', 'page', 'tuple'):
            assert row[name] is None or type(row[name]) is int
        assert row['transactionid'] is None or type(
            row['transactionid']) is str and row['transactionid'].isdecimal()
        for name in ('locktype', 'mode'):
            assert type(row[name]) is str
        assert type(row['granted']) is bool
        timestamp(row['waitstart'], True)
