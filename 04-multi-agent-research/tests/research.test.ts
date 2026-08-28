import test from "node:test";
import assert from "node:assert/strict";
import { conductResearch } from "../src/research";

test("runs three independent research agents", async () => {
  const report = await conductResearch("test question");

  assert.equal(report.results.length, 3);
});

test("preserves partial results when one agent times out", async () => {
  const report = await conductResearch("test question");

  const completed = report.results.filter(
    result => result.status === "completed"
  );

  const timedOut = report.results.filter(
    result => result.status === "timeout"
  );

  assert.equal(completed.length, 2);
  assert.equal(timedOut.length, 1);
  assert.ok(report.provenance.length >= 2);
});

test("preserves conflicting credible sources with attribution and dates", async () => {
  const report = await conductResearch("test question");

  assert.equal(report.conflicts.length, 1);
  assert.equal(report.conflicts[0].sources.length, 2);

  for (const source of report.provenance) {
    assert.ok(source.publisher);
    assert.ok(source.publicationDate);
    assert.equal(source.credible, true);
  }
});
