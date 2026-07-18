# Multi-Asset Structured Products Pricing Lab

A Python-based structured products analytics platform for pricing, payoff visualization, Greeks, scenario analysis, and client-ready trade idea generation across FX and equity derivatives.

The project is designed to simulate the workflow of a structuring desk: converting market views and client constraints into derivative-based investment or hedging solutions.

## Current Scope

This project will initially cover:

- FX Forwards
- FX Vanilla Options
- FX Barrier Options
- Equity Autocallable Notes

## Planned Analytics

- Pricing
- Payoff diagrams
- Delta, Gamma, Vega, Theta
- Scenario analysis
- Monte Carlo simulation
- Client-friendly trade idea summaries
- Product one-pagers

## Roadmap

### Phase 1: FX Pricing Foundation

- FX forward pricing
- Garman-Kohlhagen FX vanilla option pricing
- Analytical Greeks
- Payoff diagrams
- Scenario tables

### Phase 2: Exotic FX Products

- Barrier options
- Digital options
- Enhanced forwards
- Target redemption forwards

### Phase 3: Equity Structured Products

- Autocallable notes
- Reverse convertibles
- Participation notes
- Barrier notes

### Phase 4: Client-Ready Outputs

- Trade idea one-pagers
- Term sheet summaries
- Streamlit dashboard
- PDF reports


## Implemented Modules

### FX Forward

The first implemented product is a basic FX forward contract using covered interest rate parity.

The model supports:

- Theoretical forward rate calculation
- Present value / mark-to-market
- Expiry payoff
- Scenario analysis

Formula:

```text
Forward = Spot × exp((domestic_rate - foreign_rate) × maturity)