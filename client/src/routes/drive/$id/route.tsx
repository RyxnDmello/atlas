import { createFileRoute, Outlet } from "@tanstack/react-router";

export const Route = createFileRoute("/drive/$id")({
  component: Outlet,
});
