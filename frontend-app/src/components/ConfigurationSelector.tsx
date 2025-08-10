import React from "react";
import {
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  SelectChangeEvent,
  FormHelperText,
} from "@mui/material";
import { ConfigurationOption } from "@/types";

interface ConfigurationSelectorProps {
  label: string;
  value: string;
  options: ConfigurationOption[];
  onChange: (value: string) => void;
  disabled?: boolean;
  error?: boolean;
  helperText?: string;
}

export const ConfigurationSelector: React.FC<ConfigurationSelectorProps> = ({
  label,
  value,
  options,
  onChange,
  disabled = false,
  error = false,
  helperText,
}) => {
  const handleChange = (event: SelectChangeEvent<string>) => {
    onChange(event.target.value);
  };

  return (
    <FormControl fullWidth disabled={disabled} error={error}>
      <InputLabel id={`${label.toLowerCase()}-label`}>{label}</InputLabel>
      <Select
        labelId={`${label.toLowerCase()}-label`}
        id={`${label.toLowerCase()}-select`}
        value={value}
        label={label}
        onChange={handleChange}
      >
        <MenuItem value="">
          <em>Select {label}</em>
        </MenuItem>
        {options.map((option) => (
          <MenuItem key={option.id} value={option.value}>
            {option.name} {option.price > 0 && `(+€${option.price})`}
          </MenuItem>
        ))}
      </Select>
      {helperText && <FormHelperText>{helperText}</FormHelperText>}
    </FormControl>
  );
};
