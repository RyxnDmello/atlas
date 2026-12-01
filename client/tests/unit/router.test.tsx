import { afterEach, expect, test } from "bun:test";
import { existsSync, readdirSync } from "node:fs";
import { renderToString } from "react-dom/server";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import {
  createRouter,
  createMemoryHistory,
  Outlet,
  RouterProvider,
} from "@tanstack/react-router";

import "./auth/environment";

import useAuthStore from "@stores/auth";

import { routeTree } from "../../src/routeTree.gen";

const initial = useAuthStore.getInitialState();
const original = {
  ...initial,
};
const user = {
  id: "00000000-0000-4000-8000-000000000005",
  name: "Canonical <script>profile</script>",
  email: "canonical@example.test",
};
const folderPath = "/drive/00000000-0000-4000-8000-000000000005";
const filePath = "/drive/file/00000000-0000-4000-8000-000000000005/chat";
const chatPath = `${folderPath}/chat`;
const paths = [
  "/",
  "/login",
  "/register",
  "/verify",
  "/drive",
  folderPath,
  filePath,
  chatPath,
];
const protectedPath = (path: string) =>
  path === "/drive" ||
  path === folderPath ||
  path === filePath ||
  path === chatPath;

const createTestRouter = (path: string) => {
  return createRouter({
    routeTree,
    history: createMemoryHistory({
      initialEntries: [path],
    }),
    isServer: true,
  });
};

/** Loads the actual generated routes, without browser effects or HTTP. */
const renderRoute = async (path: string) => {
  const router = createTestRouter(path);
  const cache = new QueryClient();

  await router.load();

  try {
    return renderToString(
      <QueryClientProvider client={cache}>
        <RouterProvider router={router} />
      </QueryClientProvider>,
    );
  } finally {
    cache.clear();
  }
};

afterEach(() => {
  Object.assign(initial, original);
});

for (const path of paths) {
  test.each([
    "restoring",
    "authenticated",
    "unauthenticated",
    "error",
  ] as const)(
    `${path}: generated route composition protects %s visibility`,
    async (status) => {
      Object.assign(initial, {
        status,
        user: status === "authenticated" ? user : null,
      });

      const html = await renderRoute(path);

      if (status === "restoring") {
        expect(html).toContain("Checking session");
        expect(html).not.toContain("<form");
      } else if (status === "error") {
        expect(html).toContain("Retry session check");
        expect(html).not.toContain("<form");
      } else if (
        status === "authenticated" &&
        (path === filePath || path === chatPath)
      ) {
        expect(html).toContain(
          path === filePath ? "Loading file" : "Loading folder",
        );
        expect(html).not.toContain("Question");
      } else if (status === "authenticated" && protectedPath(path)) {
        expect(html).toContain("canonical@example.test");
        expect(html).toContain(
          "Canonical &lt;script&gt;profile&lt;/script&gt;",
        );
        expect(html).toContain("Logout");
        expect(html).not.toContain("<form");
      } else if (
        status === "unauthenticated" &&
        path !== "/" &&
        !protectedPath(path)
      ) {
        expect(html).toContain("<form");
      } else {
        expect(html).toContain("Redirecting");
        expect(html).not.toContain("<form");
      }

      if (status !== "authenticated" || !protectedPath(path)) {
        expect(html).not.toContain("canonical@example.test");
      }

      expect(html).not.toContain("<script>profile</script>");
    },
  );
}

test.each([
  "/dashboard",
  "/unknown",
  "/drive/invalid",
  "/drive/invalid/chat",
  "/drive/file",
  "/drive/file/invalid",
  "/drive/file/invalid/chat",
  filePath.replace("/chat", ""),
])(
  "%s has a neutral not-found result without protected content",
  async (path) => {
    Object.assign(initial, {
      status: "authenticated",
      user,
    });

    const html = await renderRoute(path);

    expect(html).toContain("Page not found.");
    expect(html).not.toContain("canonical@example.test");
    expect(html).not.toContain("Logout");
    expect(html).not.toContain("<form");
  },
);

test("the generated route tree registers the eight approved routes including independent folder chat", () => {
  const router = createTestRouter("/");

  expect(Object.keys(router.routesByPath).sort()).toEqual([
    "/",
    "/drive",
    "/drive/$id",
    "/drive/$id/chat",
    "/drive/file/$id/chat",
    "/login",
    "/register",
    "/verify",
  ]);
});

test("the drive parent owns the existing provider and three top-level children", () => {
  const router = createTestRouter("/drive");
  const parent = router.routesById["/drive"];

  expect(parent.options.component?.name).toBe("DriveLayout");
  expect(parent.options.loader).toBeUndefined();
  expect(parent.options.beforeLoad).toBeUndefined();
  expect(
    Object.values(parent.children ?? {})
      .map((route) => route.id)
      .sort(),
  ).toEqual(["/drive/", "/drive/$id", "/drive/file/$id/chat"]);

  const target = router.buildLocation({
    to: "/drive",
  });

  expect(target.pathname).toBe("/drive");
});

test("the folder layout owns only an Outlet with separate browsing and chat children", () => {
  const router = createTestRouter(folderPath);
  const layout = router.routesById["/drive/$id"];

  expect(layout.options.component).toBe(Outlet);
  expect(layout.options.loader).toBeUndefined();
  expect(layout.options.beforeLoad).toBeUndefined();
  expect(
    Object.values(layout.children ?? {})
      .map((route) => route.id)
      .sort(),
  ).toEqual(["/drive/$id/", "/drive/$id/chat"]);

  const target = router.buildLocation({
    to: "/drive/$id",
    params: {
      id: folderPath.split("/")[2],
    },
  });

  expect(target.pathname).toBe(folderPath);
});

test.each([
  ["/drive", "/drive/"],
  ["/drive/", "/drive/"],
  [folderPath, "/drive/$id/"],
  [`${folderPath}/`, "/drive/$id/"],
  [chatPath, "/drive/$id/chat"],
  [`${chatPath}/`, "/drive/$id/chat"],
  [filePath, "/drive/file/$id/chat"],
  [`${filePath}/`, "/drive/file/$id/chat"],
] as const)("%s matches exactly its nested page %s", (path, leaf) => {
  const router = createTestRouter(path);
  const matches = router.matchRoutes(path);

  expect(matches.map((match) => match.routeId)).toEqual([
    "__root__",
    "/drive",
    ...(leaf.startsWith("/drive/$id/") ? (["/drive/$id"] as const) : []),
    leaf,
  ]);
});

test("the route directory contains no old flat or unintended route definitions", () => {
  const directory = new URL("../../src/routes/", import.meta.url);
  const files = readdirSync(directory, {
    encoding: "utf8",
    recursive: true,
  })
    .map((path) => path.replaceAll("\\", "/"))
    .filter((path) => path.endsWith(".tsx"))
    .sort();

  expect(files).toEqual([
    "__root.tsx",
    "drive/$id/chat/route.tsx",
    "drive/$id/index.tsx",
    "drive/$id/route.tsx",
    "drive/file/$id/chat/route.tsx",
    "drive/index.tsx",
    "drive/route.tsx",
    "index.tsx",
    "login.tsx",
    "register.tsx",
    "verify.tsx",
  ]);
  expect(existsSync(new URL("drive.tsx", directory))).toBe(false);
});

test("memory history preserves canonical file chat and folder destinations without replay", () => {
  const history = createMemoryHistory({
    initialEntries: [folderPath, filePath],
    initialIndex: 1,
  });
  const router = createTestRouter(filePath);
  const leaf = () =>
    router.matchRoutes(history.location.pathname).at(-1)?.routeId;

  expect(leaf()).toBe("/drive/file/$id/chat");

  history.back();

  expect(history.location.pathname).toBe(folderPath);
  expect(leaf()).toBe("/drive/$id/");

  history.forward();

  expect(history.location.pathname).toBe(filePath);
  expect(leaf()).toBe("/drive/file/$id/chat");
  expect(
    router.routesById["/drive/file/$id/chat"].options.loader,
  ).toBeUndefined();
  expect(
    router.routesById["/drive/file/$id/chat"].options.beforeLoad,
  ).toBeUndefined();
});
