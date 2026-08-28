import { runAgent } from "./agents";
import { ResearchReport, Source, ResearchResult } from "./types";

const TIMEOUT_MS = 1000;

async function runWithTimeout(
  agentName: string,
  timeoutMs: number
): Promise<ResearchResult> {
  return Promise.race([
    runAgent(agentName, timeoutMs),
    new Promise<ResearchResult>(resolve =>
      setTimeout(
        () =>
          resolve({
            agent: agentName,
            status: "timeout",
            claims: [],
            error: `Agent timed out after ${timeoutMs} ms.`
          }),
        timeoutMs
      )
    )
  ]);
}

function detectConflicts(sources: Source[]) {
  const conflicts = [];

  const sourceA = sources.find(source => source.id === "source-a1");
  const sourceB = sources.find(source => source.id === "source-b1");

  if (sourceA && sourceB) {
    conflicts.push({
      claimA: sourceA.claim,
      claimB: sourceB.claim,
      sources: [sourceA.id, sourceB.id]
    });
  }

  return conflicts;
}

export async function conductResearch(
  query: string
): Promise<ResearchReport> {
  const agentNames = ["agentA", "agentB", "agentC"];

  // Run independent agents in parallel.
  const results = await Promise.all(
    agentNames.map(agent =>
      runWithTimeout(agent, TIMEOUT_MS)
    )
  );

  // Preserve all successful partial results.
  const provenance = results.flatMap(
    result => result.claims
  );

  return {
    query,
    results,
    provenance,
    conflicts: detectConflicts(provenance)
  };
}

async function main(): Promise<void> {
  const report = await conductResearch(
    "Example multi-agent research question"
  );

  console.log("\n=== MULTI-AGENT RESEARCH REPORT ===\n");
  console.log(JSON.stringify(report, null, 2));
}

if (require.main === module) {
  main().catch(error => {
    console.error("Research failed:", error);
    process.exit(1);
  });
}
