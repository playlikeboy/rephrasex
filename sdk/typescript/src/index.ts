export type RightsStatus =
  | "owned"
  | "licensed"
  | "permission_granted"
  | "research_only"
  | "unknown";

export type RewriteMode = "standard" | "simple" | "formal" | "concise";

export interface AdaptRequest {
  text: string;
  language?: string;
  mode?: RewriteMode;
  rights_status: RightsStatus;
  source_url?: string;
  attribution?: string;
}

export interface AdaptResponse {
  text: string;
  language: string;
  mode: string;
  changed_paragraphs: number;
  applied_rules: string[];
  source_url?: string | null;
  attribution?: string | null;
  review_required: boolean;
}

export class RephraseXError extends Error {
  constructor(message: string, public readonly status: number) {
    super(message);
    this.name = "RephraseXError";
  }
}

export class RephraseXClient {
  private readonly baseUrl: string;
  private readonly apiKey?: string;

  constructor(options: { baseUrl: string; apiKey?: string }) {
    this.baseUrl = options.baseUrl.replace(/\/$/, "");
    this.apiKey = options.apiKey;
  }

  async adapt(request: AdaptRequest): Promise<AdaptResponse> {
    const response = await fetch(`${this.baseUrl}/v1/adapt`, {
      method: "POST",
      headers: {
        "content-type": "application/json",
        ...(this.apiKey ? { authorization: `Bearer ${this.apiKey}` } : {}),
      },
      body: JSON.stringify(request),
    });

    if (!response.ok) {
      const body = await response.text();
      throw new RephraseXError(body || response.statusText, response.status);
    }
    return (await response.json()) as AdaptResponse;
  }
}
