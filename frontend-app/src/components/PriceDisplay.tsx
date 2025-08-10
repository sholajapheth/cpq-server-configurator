import React from "react";
import { Paper, Typography, Box } from "@mui/material";
import { Euro as EuroIcon } from "@mui/icons-material";

interface PriceDisplayProps {
  totalPrice: number;
  isLoading?: boolean;
}

export const PriceDisplay: React.FC<PriceDisplayProps> = ({
  totalPrice,
  isLoading = false,
}) => {
  return (
    <Paper
      elevation={3}
      sx={{
        p: 3,
        textAlign: "center",
        background: "linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
        color: "white",
      }}
    >
      <Box display="flex" alignItems="center" justifyContent="center" mb={1}>
        <EuroIcon sx={{ mr: 1, fontSize: 32 }} />
        <Typography variant="h4" component="div" fontWeight="bold">
          {isLoading ? "Calculating..." : `${totalPrice.toFixed(2)}`}
        </Typography>
      </Box>
      <Typography variant="body1" sx={{ opacity: 0.9 }}>
        Total Price
      </Typography>
    </Paper>
  );
};
