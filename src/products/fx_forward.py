"""
FX Forward pricing module.

This module implements a simple FX forward model using covered interest
rate parity under continuously compounded interest rates.
"""

from dataclasses import dataclass
from math import exp
from typing import Iterable, Optional

import pandas as pd


@dataclass(frozen=True)
class FXForward:
    """
    Represents a long FX forward contract.

    Convention:
        - spot is quoted as domestic currency per 1 unit of foreign currency.
        - For USDINR, spot = 83.25 means 1 USD = 83.25 INR.
        - domestic_rate is the interest rate of the quote currency.
        - foreign_rate is the interest rate of the base currency.

    Example:
        USDINR:
            domestic currency = INR
            foreign currency = USD
    """

    spot: float
    domestic_rate: float
    foreign_rate: float
    maturity: float
    notional: float = 1.0
    strike: Optional[float] = None
    currency_pair: str = "USDINR"

    def __post_init__(self) -> None:
        if self.spot <= 0:
            raise ValueError("Spot must be positive.")

        if self.maturity < 0:
            raise ValueError("Maturity cannot be negative.")

        if self.notional <= 0:
            raise ValueError("Notional must be positive.")

        if self.strike is not None and self.strike <= 0:
            raise ValueError("Strike must be positive if provided.")

    def forward_rate(self) -> float:
        """
        Calculate the theoretical FX forward rate.

        Formula:
            F = S * exp((r_domestic - r_foreign) * T)

        Returns:
            The fair forward rate.
        """
        return self.spot * exp(
            (self.domestic_rate - self.foreign_rate) * self.maturity
        )

    def contract_strike(self) -> float:
        """
        Return the contract strike.

        If no strike is provided, assume the trade is struck at the
        current fair forward rate.
        """
        if self.strike is not None:
            return self.strike

        return self.forward_rate()

    def present_value(self) -> float:
        """
        Calculate the present value of the long FX forward.

        Formula:
            PV = Notional * exp(-r_domestic * T) * (F - K)

        Where:
            F = current fair forward rate
            K = contract strike

        If K equals the fair forward rate, PV should be close to zero.
        """
        fair_forward = self.forward_rate()
        strike = self.contract_strike()
        discount_factor = exp(-self.domestic_rate * self.maturity)

        return self.notional * discount_factor * (fair_forward - strike)

    def payoff_at_expiry(self, terminal_spot: float) -> float:
        """
        Calculate payoff at expiry for a long FX forward.

        Formula:
            Payoff = Notional * (Terminal Spot - Strike)
        """
        if terminal_spot <= 0:
            raise ValueError("Terminal spot must be positive.")

        return self.notional * (terminal_spot - self.contract_strike())

    def scenario_table(
        self,
        spot_moves: Optional[Iterable[float]] = None,
    ) -> pd.DataFrame:
        """
        Generate a scenario table showing payoff under different
        terminal spot moves.

        Example:
            spot_moves = [-0.10, -0.05, 0.00, 0.05, 0.10]
        """
        if spot_moves is None:
            spot_moves = [-0.10, -0.05, 0.00, 0.05, 0.10]

        rows = []

        for move in spot_moves:
            terminal_spot = self.spot * (1 + move)
            payoff = self.payoff_at_expiry(terminal_spot)

            rows.append(
                {
                    "currency_pair": self.currency_pair,
                    "spot_move": move,
                    "terminal_spot": terminal_spot,
                    "strike": self.contract_strike(),
                    "payoff": payoff,
                }
            )

        return pd.DataFrame(rows)