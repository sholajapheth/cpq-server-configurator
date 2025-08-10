export interface ConfigurationOption {
  id: string;
  name: string;
  value: string;
  type: string;
  price: number;
  description: string;
}

export interface DependencyRule {
  id: string;
  name: string;
  description: string;
  condition: {
    option_type: string;
    value: string;
  };
  affected_option_type: string;
  affected_values: string[];
  action: string;
}

export interface PricingRule {
  id: string;
  name: string;
  description: string;
  condition: {
    option_type: string;
    value: string;
  };
  affected_option_type: string;
  discount_percentage: number;
}

export interface ConfigurationData {
  options: ConfigurationOption[];
  dependencies: DependencyRule[];
  dynamic_pricing: PricingRule[];
  base_price: number;
}

export interface ServerConfiguration {
  cpu_architecture: string;
  cpu_cores: string;
  ram: string;
  storage: string;
  os: string;
}

export interface ContactInfo {
  name: string;
  email: string;
  company: string;
  phone: string;
  message: string;
}

export interface QuoteRequest {
  configuration: ServerConfiguration;
  contact: ContactInfo;
}

export interface QuoteResponse {
  id: string;
  configuration: ServerConfiguration;
  contact: ContactInfo;
  total_price: number;
  created_at: string;
}
