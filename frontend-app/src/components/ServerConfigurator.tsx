import React, { useState, useEffect } from "react";
import {
  Container,
  Paper,
  Typography,
  Grid,
  Box,
  Alert,
  Snackbar,
  CircularProgress,
} from "@mui/material";
import { ConfigurationSelector } from "./ConfigurationSelector";
import { PriceDisplay } from "./PriceDisplay";
import { ContactForm } from "./ContactForm";
import { configurationService } from "@/services/api";

import {
  ConfigurationData,
  ServerConfiguration,
  ContactInfo,
  QuoteRequest,
} from "@/types";

export const ServerConfigurator: React.FC = () => {
  const [configData, setConfigData] = useState<ConfigurationData | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [submitting, setSubmitting] = useState(false);
  const [showSuccess, setShowSuccess] = useState(false);
  const [successMessage, setSuccessMessage] = useState("");

  const [configuration, setConfiguration] = useState<ServerConfiguration>({
    cpu_architecture: "",
    cpu_cores: "",
    ram: "",
    storage: "",
    os: "",
  });

  const [totalPrice, setTotalPrice] = useState<number>(0);
  const [availableOptions, setAvailableOptions] = useState<
    Record<string, any[]>
  >({});
  const [validationErrors, setValidationErrors] = useState<string[]>([]);

  // Load configuration data on component mount
  useEffect(() => {
    loadConfiguration();
  }, []);

  // Initialize available options from config data
  useEffect(() => {
    if (configData) {
      // Group options by type for initial load
      const optionsByType: Record<string, any[]> = {};
      configData.options.forEach((option) => {
        if (!optionsByType[option.type]) {
          optionsByType[option.type] = [];
        }
        optionsByType[option.type].push(option);
      });
      setAvailableOptions(optionsByType);
      setTotalPrice(configData.base_price);
    }
  }, [configData]);

  // Update validation and price when configuration changes
  useEffect(() => {
    const updateConfigurationState = async () => {
      if (Object.values(configuration).some((value) => value !== "")) {
        try {
          const [validationResult, priceResult] = await Promise.all([
            configurationService.validateConfiguration(configuration),
            configurationService.calculatePrice(configuration),
          ]);

          setAvailableOptions(validationResult.availableOptions);
          setValidationErrors(validationResult.errors);
          setTotalPrice(priceResult.totalPrice);
        } catch (err) {
          console.error("Error updating configuration state:", err);
        }
      } else if (configData) {
        // Reset to initial state when configuration is empty
        const optionsByType: Record<string, any[]> = {};
        configData.options.forEach((option) => {
          if (!optionsByType[option.type]) {
            optionsByType[option.type] = [];
          }
          optionsByType[option.type].push(option);
        });
        setAvailableOptions(optionsByType);
        setTotalPrice(configData.base_price);
        setValidationErrors([]);
      }
    };

    updateConfigurationState();
  }, [configuration, configData]);

  const loadConfiguration = async () => {
    try {
      setLoading(true);
      setError(null);
      const data = await configurationService.getConfiguration();
      setConfigData(data);
    } catch (err) {
      setError("Failed to load configuration options. Please try again later.");
      console.error("Error loading configuration:", err);
    } finally {
      setLoading(false);
    }
  };

  const handleConfigurationChange = (category: string, value: string) => {
    setConfiguration((prev) => ({
      ...prev,
      [category]: value,
    }));
  };

  const getAvailableOptions = (category: string) => {
    return availableOptions[category] || [];
  };

  const getTotalPrice = (): number => {
    return totalPrice;
  };

  const validateConfiguration = () => {
    return {
      isValid: validationErrors.length === 0,
      errors: validationErrors,
    };
  };

  const handleSubmitQuote = async (contactInfo: ContactInfo) => {
    const validation = validateConfiguration();
    if (!validation.isValid) {
      setError(`Configuration error: ${validation.errors.join(", ")}`);
      return;
    }

    try {
      setSubmitting(true);
      setError(null);

      const quoteRequest: QuoteRequest = {
        configuration,
        contact: contactInfo,
      };

      const response = await configurationService.createQuote(quoteRequest);

      setSuccessMessage(
        `Quote submitted successfully! Quote ID: ${response.id}`
      );
      setShowSuccess(true);

      // Reset configuration after successful submission
      setConfiguration({
        cpu_architecture: "",
        cpu_cores: "",
        ram: "",
        storage: "",
        os: "",
      });
    } catch (err) {
      setError("Failed to submit quote. Please try again.");
      console.error("Error submitting quote:", err);
    } finally {
      setSubmitting(false);
    }
  };

  if (loading) {
    return (
      <Container maxWidth="lg" sx={{ py: 4 }}>
        <Box
          display="flex"
          justifyContent="center"
          alignItems="center"
          minHeight="400px"
        >
          <CircularProgress size={60} />
        </Box>
      </Container>
    );
  }

  if (error && !configData) {
    return (
      <Container maxWidth="lg" sx={{ py: 4 }}>
        <Alert severity="error" sx={{ mb: 2 }}>
          {error}
        </Alert>
        <Box display="flex" justifyContent="center">
          <button onClick={loadConfiguration}>Retry</button>
        </Box>
      </Container>
    );
  }

  if (!configData) {
    return null;
  }

  const validation = validateConfiguration();

  return (
    <Container maxWidth="lg" sx={{ py: 4 }}>
      <Typography
        variant="h3"
        component="h1"
        gutterBottom
        align="center"
        sx={{ mb: 4 }}
      >
        Server Rental Configurator
      </Typography>

      <Grid container spacing={4}>
        {/* Configuration Section */}
        <Grid item xs={12} md={8}>
          <Paper elevation={3} sx={{ p: 3 }}>
            <Typography variant="h5" gutterBottom>
              Configure Your Server
            </Typography>

            <Grid container spacing={3}>
              <Grid item xs={12} sm={6}>
                <ConfigurationSelector
                  label="CPU Architecture"
                  value={configuration.cpu_architecture}
                  options={getAvailableOptions("cpu_architecture")}
                  onChange={(value) =>
                    handleConfigurationChange("cpu_architecture", value)
                  }
                  error={
                    !!validation.errors.find((e) =>
                      e.includes("cpu architecture")
                    )
                  }
                  helperText={validation.errors.find((e) =>
                    e.includes("cpu architecture")
                  )}
                />
              </Grid>

              <Grid item xs={12} sm={6}>
                <ConfigurationSelector
                  label="CPU Cores"
                  value={configuration.cpu_cores}
                  options={getAvailableOptions("cpu_cores")}
                  onChange={(value) =>
                    handleConfigurationChange("cpu_cores", value)
                  }
                  error={
                    !!validation.errors.find((e) => e.includes("cpu cores"))
                  }
                  helperText={validation.errors.find((e) =>
                    e.includes("cpu cores")
                  )}
                />
              </Grid>

              <Grid item xs={12} sm={6}>
                <ConfigurationSelector
                  label="RAM"
                  value={configuration.ram}
                  options={getAvailableOptions("ram")}
                  onChange={(value) => handleConfigurationChange("ram", value)}
                  error={!!validation.errors.find((e) => e.includes("ram"))}
                  helperText={validation.errors.find((e) => e.includes("ram"))}
                />
              </Grid>

              <Grid item xs={12} sm={6}>
                <ConfigurationSelector
                  label="Storage"
                  value={configuration.storage}
                  options={getAvailableOptions("storage")}
                  onChange={(value) =>
                    handleConfigurationChange("storage", value)
                  }
                  error={!!validation.errors.find((e) => e.includes("storage"))}
                  helperText={validation.errors.find((e) =>
                    e.includes("storage")
                  )}
                />
              </Grid>

              <Grid item xs={12}>
                <ConfigurationSelector
                  label="Operating System"
                  value={configuration.os}
                  options={getAvailableOptions("os")}
                  onChange={(value) => handleConfigurationChange("os", value)}
                  error={!!validation.errors.find((e) => e.includes("os"))}
                  helperText={validation.errors.find((e) => e.includes("os"))}
                />
              </Grid>
            </Grid>

            {validation.errors.length > 0 && (
              <Alert severity="warning" sx={{ mt: 2 }}>
                {validation.errors.join(", ")}
              </Alert>
            )}
          </Paper>
        </Grid>

        {/* Price and Contact Section */}
        <Grid item xs={12} md={4}>
          <Box sx={{ display: "flex", flexDirection: "column", gap: 3 }}>
            <PriceDisplay totalPrice={getTotalPrice()} />

            <Paper elevation={3} sx={{ p: 3 }}>
              <ContactForm
                onSubmit={handleSubmitQuote}
                isSubmitting={submitting}
              />
            </Paper>
          </Box>
        </Grid>
      </Grid>

      {/* Success Snackbar */}
      <Snackbar
        open={showSuccess}
        autoHideDuration={6000}
        onClose={() => setShowSuccess(false)}
        anchorOrigin={{ vertical: "bottom", horizontal: "center" }}
      >
        <Alert
          onClose={() => setShowSuccess(false)}
          severity="success"
          sx={{ width: "100%" }}
        >
          {successMessage}
        </Alert>
      </Snackbar>

      {/* Error Snackbar */}
      <Snackbar
        open={!!error}
        autoHideDuration={6000}
        onClose={() => setError(null)}
        anchorOrigin={{ vertical: "bottom", horizontal: "center" }}
      >
        <Alert
          onClose={() => setError(null)}
          severity="error"
          sx={{ width: "100%" }}
        >
          {error}
        </Alert>
      </Snackbar>
    </Container>
  );
};
