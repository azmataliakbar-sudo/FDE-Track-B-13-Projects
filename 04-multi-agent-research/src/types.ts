export type Source = {
  id: string;
  title: string;
  publisher: string;
  publicationDate: string;
  claim: string;
  credible: boolean;
};

export type ResearchResult = {
  agent: string;
  status: "completed" | "timeout";
  claims: Source[];
  error?: string;
};

export type ResearchReport = {
  query: string;
  results: ResearchResult[];
  provenance: Source[];
  conflicts: {
    claimA: string;
    claimB: string;
    sources: string[];
  }[];
};
