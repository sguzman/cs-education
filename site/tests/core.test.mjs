import test from "node:test";
import assert from "node:assert/strict";
import {scoreAttempt, band, validateAnswers, progressCount} from "../assets/core.mjs";

const bank = {batches: [[
  {id:"Q1",competency:"Ownership"}, {id:"Q2",competency:"Async"},
  {id:"Q3",competency:"Async"}, {id:"Q4",competency:"Async"},
  {id:"Q5",competency:"Async"}
]]};
const key = Object.fromEntries(bank.batches.flat().map(q => [q.id,{answer:"A",explanation:"Keyed"}]));

test("IDK is incorrect, and is also counted as an unknown", () => {
  const result = scoreAttempt(bank,key,{Q1:"A",Q2:"B",Q3:"IDK",Q4:"SKIP"});
  assert.equal(result.total.correct,1);
  assert.equal(result.total.incorrect,2);
  assert.equal(result.total.idk,1);
  assert.equal(result.total.skipped,1);
  assert.equal(result.total.unanswered,1);
  assert.equal(result.total.scored,3);
  assert.equal(result.total.percent,100/3);
  assert.equal(result.byCompetency.Async.percent,0);
});
test("skips and missing responses do not score as zero", () => {
  const result = scoreAttempt(bank,key,{Q1:"SKIP"});
  assert.equal(result.total.percent,null);
  assert.equal(result.byCompetency.Ownership.percent,null);
  assert.equal(band(null),"Unassessed");
});
test("invalid answers and missing keys are rejected", () => {
  assert.throws(() => validateAnswers(bank,{Q1:"Z"}));
  assert.throws(() => validateAnswers(bank,{OTHER:"A"}));
  assert.throws(() => scoreAttempt(bank,{},{}));
  assert.equal(progressCount(bank,{Q1:"IDK",Q2:"SKIP"}),2);
});
test("bands use unrounded scores", () => {
  assert.equal(band(89.99),"B");
  assert.equal(band(90),"A");
  assert.equal(band(0),"F");
});


test("timeline orders dated results and preserves undated records", async () => {
  const {splitTimeline} = await import("../assets/core.mjs");
  const a = {at:"2026-12-26", id:"a"}, b = {at:"2026-12-24T18:00:00Z", id:"b"};
  const missing = {at:null, id:"missing"}, invalid = {at:"unknown", id:"invalid"};
  assert.deepEqual(splitTimeline([a, missing, b, invalid]), {
    dated:[b,a], undated:[missing,invalid]
  });
});
