import { expect, test } from "bun:test";

import { citationSchema } from "@schemas/ask/ask";

const citation = {
  index: 0,
  file_id: "25bca73f-3610-443c-9f74-8c2c2f91a54c",
  file_name: "Canonical.md",
  chunk_index: 7,
  page: null,
  heading: "",
  section: null,
  excerpt: "",
};

test("requires the unified identity fields and preserves the original chunk index", () => {
  expect(citationSchema.parse(citation)).toEqual(citation);

  for (const field of ["file_id", "file_name", "chunk_index"]) {
    const legacy: Record<string, unknown> = {
      ...citation,
    };
    delete legacy[field];

    expect(citationSchema.safeParse(legacy).success).toBe(false);
  }
});

test("rejects invalid UUIDs, blank names and invalid source indexes", () => {
  for (const invalid of [
    {
      file_id: "invalid",
    },
    {
      file_name: " \n",
    },
    {
      chunk_index: -1,
    },
    {
      chunk_index: 1.5,
    },
    {
      index: -1,
    },
  ]) {
    expect(
      citationSchema.safeParse({
        ...citation,
        ...invalid,
      }).success,
    ).toBe(false);
  }
});
