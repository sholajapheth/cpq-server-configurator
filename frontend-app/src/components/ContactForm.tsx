import React, { useState } from "react";
import {
  TextField,
  Button,
  Box,
  Typography,
  Alert,
  CircularProgress,
} from "@mui/material";
import { ContactInfo } from "@/types";

interface ContactFormProps {
  onSubmit: (contactInfo: ContactInfo) => Promise<void>;
  isSubmitting: boolean;
}

export const ContactForm: React.FC<ContactFormProps> = ({
  onSubmit,
  isSubmitting,
}) => {
  const [formData, setFormData] = useState<ContactInfo>({
    name: "",
    email: "",
    company: "",
    phone: "",
    message: "",
  });

  const [errors, setErrors] = useState<Partial<ContactInfo>>({});

  const validateForm = (): boolean => {
    const newErrors: Partial<ContactInfo> = {};

    if (!formData.name.trim()) {
      newErrors.name = "Name is required";
    }

    if (!formData.email.trim()) {
      newErrors.email = "Email is required";
    } else if (!/\S+@\S+\.\S+/.test(formData.email)) {
      newErrors.email = "Email is invalid";
    }

    if (!formData.company.trim()) {
      newErrors.company = "Company is required";
    }

    if (!formData.phone.trim()) {
      newErrors.phone = "Phone is required";
    }

    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleChange =
    (field: keyof ContactInfo) =>
    (event: React.ChangeEvent<HTMLInputElement>) => {
      setFormData((prev) => ({
        ...prev,
        [field]: event.target.value,
      }));

      // Clear error when user starts typing
      if (errors[field]) {
        setErrors((prev) => ({
          ...prev,
          [field]: undefined,
        }));
      }
    };

  const handleSubmit = async (event: React.FormEvent) => {
    event.preventDefault();

    if (validateForm()) {
      try {
        await onSubmit(formData);
        // Reset form on successful submission
        setFormData({
          name: "",
          email: "",
          company: "",
          phone: "",
          message: "",
        });
      } catch (error) {
        console.error("Error submitting form:", error);
      }
    }
  };

  return (
    <Box component="form" onSubmit={handleSubmit} sx={{ mt: 3 }}>
      <Typography variant="h6" gutterBottom>
        Contact Information
      </Typography>

      <Box
        sx={{
          display: "grid",
          gap: 2,
          gridTemplateColumns: { xs: "1fr", md: "1fr 1fr" },
        }}
      >
        <TextField
          label="Full Name"
          value={formData.name}
          onChange={handleChange("name")}
          error={!!errors.name}
          helperText={errors.name}
          required
          fullWidth
        />

        <TextField
          label="Email"
          type="email"
          value={formData.email}
          onChange={handleChange("email")}
          error={!!errors.email}
          helperText={errors.email}
          required
          fullWidth
        />

        <TextField
          label="Company"
          value={formData.company}
          onChange={handleChange("company")}
          error={!!errors.company}
          helperText={errors.company}
          required
          fullWidth
        />

        <TextField
          label="Phone"
          value={formData.phone}
          onChange={handleChange("phone")}
          error={!!errors.phone}
          helperText={errors.phone}
          required
          fullWidth
        />
      </Box>

      <TextField
        label="Additional Message"
        value={formData.message}
        onChange={handleChange("message")}
        multiline
        rows={4}
        fullWidth
        sx={{ mt: 2 }}
      />

      <Button
        type="submit"
        variant="contained"
        size="large"
        fullWidth
        disabled={isSubmitting}
        sx={{ mt: 3 }}
      >
        {isSubmitting ? (
          <CircularProgress size={24} color="inherit" />
        ) : (
          "Request Quote"
        )}
      </Button>
    </Box>
  );
};
