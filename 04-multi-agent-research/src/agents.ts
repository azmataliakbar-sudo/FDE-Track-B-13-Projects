import { Source, ResearchResult } from "./types";

const sources: Record<string, Source[]> = {
  agentA: [
    {
      id: "source-a1",
      title: "Research Source A",
      publisher: "Publisher A",
      publicationDate: "2026-08-20",
      claim: "The research subject has a higher measured value according to Source A.",
      credible: true
    }
  ],
  agentB: [
    {
      id: "source-b1",
      title: "Research Source B",
      publisher: "Publisher B",
      publicationDate: "2026-08-22",
      claim: "The research subject has a lower measured value according to Source B.",
      credible: true
    }
  ],
  agentC: [
    {
      id: "source-c1",
      title: "Research Source C",
      publisher: "Publisher C",
      publicationDate: "2026-08-24",
      claim: "Source C provides additional context about the research subject.",
      credible: true
    }
  ]
};

function delay(ms: number): Promise<void> {
  return new Promise(resolve => setTimeout(resolve, ms));
}

export async function runAgent(
  agentName: string,
  timeoutMs = 1000
): Promise<ResearchResult> {
  if (agentName === "agentC") {
    await delay(timeoutMs + 200);
  } else {
    await delay(100);
  }

  const result = sources[agentName];

  if (!result) {
    return {
      agent: agentName,
      status: "timeout",
      claims: [],
      error: "Agent failed to return results."
    };
  }

  return {
    agent: agentName,
    status: "completed",
    claims: result
  };
}
