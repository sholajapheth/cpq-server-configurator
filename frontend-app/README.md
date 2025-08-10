# CPQ Server Configurator - Frontend

A React Next.js frontend application for configuring and quoting data center server rentals. This application implements a complete CPQ (Configure, Price, Quote) system with dynamic pricing rules and dependency management.

## Features

- **Real-time Configuration**: Interactive UI for selecting server components (CPU, RAM, Storage, OS)
- **Dynamic Pricing**: Real-time price calculation with business rules (e.g., ARM64 RAM discount)
- **Dependency Management**: Enforce compatibility rules (e.g., Windows not available on ARM64)
- **Contact Form**: Complete quote request form with customer information
- **Responsive Design**: Modern, mobile-friendly interface using Material-UI
- **Error Handling**: Comprehensive error handling and user feedback
- **TypeScript**: Full TypeScript support for better development experience

## Technology Stack

- **Framework**: Next.js 14 with React 18
- **UI Library**: Material-UI (MUI) v5
- **Styling**: Emotion CSS-in-JS
- **HTTP Client**: Axios
- **Language**: TypeScript
- **Development**: ESLint, TypeScript compiler

## Quick Start

### Prerequisites

- Node.js 18+ 
- npm or yarn
- Backend API running on http://localhost:8000

### Installation

1. **Install dependencies**
   ```bash
   npm install
   # or
   yarn install
   ```

2. **Start the development server**
   ```bash
   npm run dev
   # or
   yarn dev
   ```

3. **Open your browser**
   Navigate to [http://localhost:3000](http://localhost:3000)

## Development Commands

```bash
# Start development server
npm run dev

# Build for production
npm run build

# Start production server
npm start

# Run linting
npm run lint
```

## Project Structure

```
frontend-app/
├── src/
│   ├── components/
│   │   ├── ConfigurationSelector.tsx    # Reusable selector component
│   │   ├── ContactForm.tsx              # Contact information form
│   │   ├── PriceDisplay.tsx             # Price display component
│   │   └── ServerConfigurator.tsx       # Main configurator component
│   ├── pages/
│   │   ├── _app.tsx                     # App wrapper with theme
│   │   └── index.tsx                    # Main page
│   ├── services/
│   │   └── api.ts                       # API service layer
│   ├── types/
│   │   └── index.ts                     # TypeScript type definitions
│   └── utils/
│       └── priceCalculator.ts           # Price calculation logic
├── package.json
├── next.config.js
├── tsconfig.json
└── README.md
```

## Architecture

### Design Principles

1. **Component-Based Architecture**: Modular, reusable components
2. **Type Safety**: Full TypeScript implementation
3. **Separation of Concerns**: Business logic separated from UI components
4. **Error Handling**: Comprehensive error handling and user feedback
5. **Responsive Design**: Mobile-first approach with Material-UI

### Key Components

- **ServerConfigurator**: Main component orchestrating the entire application
- **ConfigurationSelector**: Reusable dropdown component for all configuration options
- **PriceDisplay**: Visual price display with gradient styling
- **ContactForm**: Form component with validation and error handling
- **PriceCalculator**: Utility class for price calculation and dependency validation
- **API Service**: Centralized API communication layer

## API Integration

The frontend communicates with the backend API through the following endpoints:

- `GET /api/configuration` - Fetch all configuration options and rules
- `POST /api/quote` - Submit quote request with configuration and contact info
- `GET /api/quote/{id}` - Retrieve specific quote
- `GET /api/quotes` - Retrieve all quotes

### Configuration Data Structure

The backend provides configuration data in the following format:

```typescript
interface ConfigurationData {
  options: ConfigurationOption[];
  dependencies: DependencyRule[];
  pricing_rules: PricingRule[];
  base_price: number;
}
```

## Business Logic Implementation

### Price Calculation
The frontend calculates prices dynamically based on:
1. Base server price from backend
2. Selected configuration options
3. Dynamic pricing rules (e.g., ARM64 RAM discount)

### Dependency Validation
The frontend enforces business rules such as:
- Windows OS not available on ARM64 CPU
- All other combinations are valid

### Dynamic Pricing
Special pricing rules are applied:
- RAM is 20% cheaper when ARM64 CPU is selected

## User Experience Features

### Real-time Updates
- Price updates immediately as user makes selections
- Configuration options are filtered based on dependencies
- Form validation provides immediate feedback

### Error Handling
- Network error handling with retry options
- Form validation with clear error messages
- Configuration validation with dependency warnings

### Responsive Design
- Mobile-friendly interface
- Adaptive layout for different screen sizes
- Touch-friendly controls

## Configuration Options

The application supports the following server configuration options:

| Component | Options | Base Price | Additional Cost |
|-----------|---------|------------|-----------------|
| **Base Server** | - | €50 | - |
| **CPU Architecture** | AMD Ryzen 9, ARM64, Intel Xeon Silver | €0, €0, €49 | - |
| **CPU Cores** | 4, 8, 16 cores | €0, €80, €160 | - |
| **RAM** | 16 GB, 32 GB, 64 GB | €0, €29, €99 | - |
| **Storage** | 480 GB NVMe, 1TB SSD, 2TB HDD | €0, €20, €15 | - |
| **OS** | Ubuntu, Windows 11, Windows Server 2022 | €0, €29, €99 | - |

## Business Rules

1. **Dependency Rule**: Windows operating systems are not available when ARM64 CPU is selected
2. **Dynamic Pricing Rule**: RAM is 20% cheaper when ARM64 CPU is selected

## Assumptions and Design Decisions

1. **Backend Integration**: Assumes backend API is running on localhost:8000
2. **No Authentication**: No authentication system as per requirements
3. **In-Memory Storage**: Quotes are stored in backend memory as specified
4. **Real-time Validation**: Configuration validation happens in real-time
5. **Responsive Design**: Mobile-first approach with Material-UI
6. **Error Recovery**: Graceful error handling with retry mechanisms
7. **Type Safety**: Full TypeScript implementation for better development experience

## Environment Variables

The application uses the following environment variables:

- `NEXT_PUBLIC_API_URL`: Backend API URL (defaults to http://localhost:8000)

## Development Notes

### Code Quality
- TypeScript for type safety
- ESLint for code quality
- Component-based architecture
- Comprehensive error handling

### Performance
- Optimized re-renders with React hooks
- Efficient price calculation
- Minimal API calls with proper caching

### Accessibility
- ARIA labels and semantic HTML
- Keyboard navigation support
- Screen reader compatibility
- High contrast color schemes

## Future Enhancements

1. **State Management**: Add Redux or Zustand for complex state management
2. **Caching**: Implement client-side caching for configuration data
3. **Offline Support**: Add service worker for offline functionality
4. **Testing**: Add unit and integration tests
5. **Analytics**: Add user behavior tracking
6. **Internationalization**: Add multi-language support
7. **Progressive Web App**: Add PWA features

## Troubleshooting

### Common Issues

1. **Backend Connection Error**
   - Ensure backend is running on http://localhost:8000
   - Check network connectivity
   - Verify CORS settings on backend

2. **Build Errors**
   - Clear node_modules and reinstall: `rm -rf node_modules && npm install`
   - Check TypeScript configuration
   - Verify all dependencies are installed

3. **Runtime Errors**
   - Check browser console for error messages
   - Verify API responses match expected format
   - Check network tab for failed requests

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Run the test suite
6. Submit a pull request

## License

This project is part of the CPQ Server Configurator challenge. 