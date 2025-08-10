import axios from "axios";
import {
  ConfigurationData,
  QuoteRequest,
  QuoteResponse,
  ServerConfiguration,
} from "@/types";

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    "Content-Type": "application/json",
  },
});

export const configurationService = {
  async getConfiguration(): Promise<ConfigurationData> {
    const response = await api.get("/api/configuration");
    return response.data;
  },

  async validateConfiguration(configuration: ServerConfiguration): Promise<{
    isValid: boolean;
    availableOptions: Record<string, any[]>;
    errors: string[];
  }> {
    const response = await api.post(
      "/api/configuration/validate",
      configuration
    );
    return response.data;
  },

  async calculatePrice(configuration: ServerConfiguration): Promise<{
    totalPrice: number;
  }> {
    const response = await api.post("/api/configuration/price", configuration);
    return response.data;
  },

  async createQuote(quoteRequest: QuoteRequest): Promise<QuoteResponse> {
    const response = await api.post("/api/quote", quoteRequest);
    return response.data;
  },

  async getQuote(quoteId: string): Promise<QuoteResponse> {
    const response = await api.get(`/api/quote/${quoteId}`);
    return response.data;
  },

  async getAllQuotes(): Promise<QuoteResponse[]> {
    const response = await api.get("/api/quotes");
    return response.data;
  },
};
