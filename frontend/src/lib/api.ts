export const API_BASE_URL = "http://localhost:8000";

export type ScoreResponse = {
  ticker: string;
  score: {
    total_score: number;
    business_quality: number;
    financial_strength: number;
    valuation: number;
    governance_risk: number;
    recommendation: string;
  };
  explanation: string;
  risks: string[];
};

export const fetchAnalysis = async (ticker: string): Promise<ScoreResponse> => {
  const response = await fetch(`${API_BASE_URL}/analysis/${ticker}`);
  if (!response.ok) {
    throw new Error("Failed to fetch analysis");
  }
  return response.json();
};
