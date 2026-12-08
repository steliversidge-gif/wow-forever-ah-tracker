"""Settings: config.toml for behaviour, environment (.env) for secrets."""

from __future__ import annotations

import os
import tomllib
from dataclasses import dataclass, field, fields
from pathlib import Path

from dotenv import load_dotenv

FACTIONS = ("alliance", "horde", "blackwater")


@dataclass(frozen=True)
class Fees:
    faction_cut: float = 0.05
    neutral_cut: float = 0.15
    deposit_rate: float = 0.60          # share of vendor value for a 24h listing, as charged in game
    neutral_deposit_rate: float = 3.00
    min_deposit: int = 100
    listing_hours: int = 24


@dataclass(frozen=True)
class Tuning:
    market_fraction: float = 0.15       # "market price" = mean of the cheapest 15% of units
    lookback_days: float = 7
    junk_multiple: float = 5.0          # listings above 5x the going price are ignored as junk
    family_multiple: float = 10.0       # ...and so is a variant priced above 10x its sibling variants
    stats_retention_days: float = 7
    daily_retention_days: float = 90    # daily per-item summaries outlive the hourly rows
    max_gap_hours: float = 3.0          # longer gaps between snapshots: outcomes are unknowable
    noncommodity_tolerance: float = 1.2 # gear sells up to 20% above the cheapest survivor
    horizon_days: float = 1.0
    # How far "sells in" is stretched beyond the raw estimate. These are starting values:
    # with auto_stretch on, the scorecard re-tunes each one daily (see scorecard.recalibrate).
    stretch_flip: float = 1.5
    stretch_dip: float = 1.0
    stretch_craft: float = 1.5
    stretch_export: float = 2.0
    auto_stretch: bool = True
    repeat_miss_penalty: int = 15       # risk points added when the same trade missed last time
    max_levels: int = 40
    dip_threshold: float = 0.25
    dip_target: float = 0.90            # resell a dip at 90% of the typical price
    dip_max_markup: float = 1.5         # a DIP never hopes for more than 1.5x the current market price
    dip_max_days: float = 1.0           # no DIP expected to take longer than this to sell
    dip_max_fall: float = 0.10          # no DIP while the price is falling faster than this a day
    min_history_snaps: int = 6
    min_profit: int = 100
    min_roi: float = 0.05
    export_min_sold: int = 3            # Blackwater sales seen before an EXPORT is suggested
    craft_vendor_max: int = 200         # most crafts to suggest when the result is sold to a vendor
    craft_max: int = 20                 # most crafts of one recipe to suggest at a time
    disenchant_max: int = 10            # most pieces of one item to suggest buying to disenchant
    disenchant_margin: float = 0.20     # materials must be worth this much more than the price paid
    ladder_levels: int = 25             # order-book depth exported per item


@dataclass(frozen=True)
class Settings:
    root: Path
    region: str = "eu"
    ruleset: int = 2
    locale: str = "en_GB"
    home_faction: str = "alliance"
    unavailable_recipes: tuple[str, ...] = ()   # crafted items to leave out: their recipe cannot be learned
    vendor_prices: dict[int, int] = field(default_factory=dict)   # item id -> copper, checked in game
    houses: dict[str, int] = field(default_factory=lambda: {f: 0 for f in FACTIONS})
    fees: Fees = field(default_factory=Fees)
    tuning: Tuning = field(default_factory=Tuning)
    client_id: str = ""
    client_secret: str = ""

    @property
    def db_path(self) -> Path:
        return self.root / "data" / "forever_ah.db"

    @property
    def dist_path(self) -> Path:
        return self.root / "dist"


def _pick(cls, raw: dict):
    """Build a dataclass from a TOML table, rejecting unknown keys so typos surface."""
    known = {f.name for f in fields(cls)}
    unknown = set(raw) - known
    if unknown:
        raise ValueError(f"Unknown {cls.__name__} setting(s) in config.toml: {sorted(unknown)}")
    return cls(**raw)


def load_settings(root: Path | None = None) -> Settings:
    root = Path(root or os.environ.get("FOREVER_AH_HOME") or Path.cwd()).resolve()
    load_dotenv(root / ".env")
    raw: dict = {}
    cfg = root / "config.toml"
    if cfg.exists():
        raw = tomllib.loads(cfg.read_text(encoding="utf-8"))
    houses = {f: 0 for f in FACTIONS}
    houses.update({k: int(v) for k, v in raw.get("houses", {}).items() if k in FACTIONS})
    home = str(raw.get("home_faction", "alliance")).lower()
    if home not in FACTIONS:
        raise ValueError(f"home_faction in config.toml must be one of {list(FACTIONS)}, not {home!r}")
    return Settings(
        root=root,
        region=str(raw.get("region", "eu")).lower(),
        ruleset=int(raw.get("ruleset", 2)),
        locale=str(raw.get("locale", "en_GB")),
        home_faction=home,
        unavailable_recipes=tuple(str(n).strip().lower() for n in raw.get("unavailable_recipes", [])),
        vendor_prices={int(k): int(v) for k, v in raw.get("vendor_prices", {}).items()},
        houses=houses,
        fees=_pick(Fees, raw.get("fees", {})),
        tuning=_pick(Tuning, raw.get("tuning", {})),
        client_id=os.environ.get("BLIZZARD_CLIENT_ID", ""),
        client_secret=os.environ.get("BLIZZARD_CLIENT_SECRET", ""),
    )
