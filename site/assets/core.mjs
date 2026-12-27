// Pure assessment functions shared by the browser and Node tests.
export const CHOICES = ["A", "B", "C", "D", "IDK", "SKIP"];

export function scoreAttempt(bank, key, answers = {}) {
  const questions = bank.batches.flat();
  const validIds = new Set(questions.map(q => q.id));
  for (const [id, answer] of Object.entries(answers)) {
    if (!validIds.has(id) || !CHOICES.includes(answer)) {
      throw new Error("Invalid answer record: " + id);
    }
  }
  const empty = () => ({correct: 0, incorrect: 0, idk: 0, skipped: 0, unanswered: 0, available: 0, percent: null});
  const total = empty(), byCompetency = {}, items = [];
  for (const q of questions) {
    const expected = key[q.id]?.answer;
    if (!["A", "B", "C", "D"].includes(expected)) throw new Error("Missing key: " + q.id);
    const selected = answers[q.id];
    const outcome = selected === undefined ? "unanswered" :
      selected === "SKIP" ? "skipped" :
      selected === "IDK" ? "idk" :
      selected === expected ? "correct" : "incorrect";
    const domain = byCompetency[q.competency] ??= empty();
    for (const counter of [total, domain]) {
      counter.available++;
      if (outcome === "idk") {
        counter.idk++;
        counter.incorrect++; // IDK is a wrong answer, included in the wrong total.
      } else {
        counter[outcome]++;
      }
    }
    items.push({id: q.id, selected: selected ?? null, expected, outcome,
      competency: q.competency, explanation: key[q.id].explanation || ""});
  }
  for (const counter of [total, ...Object.values(byCompetency)]) {
    counter.scored = counter.correct + counter.incorrect;
    counter.percent = counter.scored ? 100 * counter.correct / counter.scored : null;
  }
  return {total, byCompetency, items};
}

export function band(percent) {
  if (percent === null || !Number.isFinite(percent)) return "Unassessed";
  return percent >= 90 ? "A" : percent >= 80 ? "B" :
    percent >= 70 ? "C" : percent >= 60 ? "D" : "F";
}

export function validateAnswers(bank, answers) {
  if (!answers || typeof answers !== "object" || Array.isArray(answers)) {
    throw new Error("Answers must be an object.");
  }
  const ids = new Set(bank.batches.flat().map(q => q.id));
  for (const [id, value] of Object.entries(answers)) {
    if (!ids.has(id) || !CHOICES.includes(value)) throw new Error("Invalid answer: " + id);
  }
  return answers;
}

export function progressCount(bank, answers) {
  return bank.batches.flat().filter(q => Object.hasOwn(answers, q.id)).length;
}


// Preserve undated records separately instead of inventing a date for them.
export function splitTimeline(entries) {
  const dated = [], undated = [];
  for (const entry of entries) {
    if (entry.at && !Number.isNaN(Date.parse(entry.at))) dated.push(entry);
    else undated.push(entry);
  }
  dated.sort((a,b) => Date.parse(a.at) - Date.parse(b.at));
  return {dated, undated};
}
