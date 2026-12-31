"""Runtime configuration for the core.

Every runtime value this module reads comes from :mod:`forgel.settings`,
the engine's one settings catalog: the environment value over the stored
value over the catalog's default. The paths that decide where the engine
and its bundled data live are bootstrap settings and stay here.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from . import settings as settings_store
from .model_profiles import default_profile


@dataclass(frozen=True)
class Settings:
    """Paths used by the core.

    ``home`` holds the ledger and generated projects. ``registry_path`` points at
    the recipe catalog. ``templates_path`` points at the bundled project templates.
    """

    home: Path
    registry_path: Path
    templates_path: Path
    jurisdiction_path: Path
    qa_runtime: str = "auto"
    sandbox: str = "local"
    sandbox_host: str = ""
    sandbox_image: str = ""
    sandbox_projects_root: str = ""
    sandbox_network: str = "none"
    sandbox_cpus: str = "2"
    sandbox_memory: str = "2g"
    sandbox_pids: int = 512
    sandbox_images: tuple[str, ...] = ()
    sandbox_require_digest: bool = False
    sandbox_read_only: bool = True
    context_window: int = default_profile().context_window
    model_input_price: float = default_profile().input_price
    model_cache_input_price: float = 0.0
    model_output_price: float = default_profile().output_price
    # The runtime reads the policy from the environment (off-peak by default).
    # Direct construction defaults to "always" so library and test code does
    # not become time-dependent.
    peak_policy: str = "always"
    peak_hours: str = default_profile().peak_windows
    timezone: str = ""
    # Post-agent pipeline: on in the runtime, off for direct construction so
    # library and test code does not spawn extra model/test calls by accident.
    task_qa: bool = False
    task_review: bool = False
    free_text_spec: bool = False
    product_agent: bool = False
    retry_backoff: tuple[int, ...] = (1, 5, 15, 30, 60)

    @classmethod
    def from_env(cls, home: str | Path | None = None) -> Settings:
        """Build settings from an optional explicit home and the catalog."""

        home_path = (
            Path(home)
            if home is not None
            else Path(os.environ.get("FORGEL_HOME", Path.home() / ".forgel"))
        ).expanduser().resolve()
        # Readers that have no home of their own resolve stored values from
        # the engine home this process works in.
        settings_store.bind_home(home_path)
        package_dir = Path(__file__).resolve().parent
        repo_root = package_dir.parents[1]
        # The wheel carries the data under ``forgel/data``; a source checkout
        # keeps it at the repository root.
        data_dir = package_dir / "data"
        default_registry = data_dir / "registry" / "recipes.json"
        if not default_registry.exists():
            default_registry = repo_root / "registry" / "recipes.json"
        registry_path = Path(
            os.environ.get("FORGEL_REGISTRY", default_registry)
        )
        templates_path = Path(__file__).resolve().parent / "templates"
        default_jurisdictions = data_dir / "jurisdiction"
        if not default_jurisdictions.exists():
            default_jurisdictions = repo_root / "jurisdiction"
        jurisdiction_path = Path(
            os.environ.get("FORGEL_JURISDICTIONS", default_jurisdictions)
        )

        def read(key: str) -> object:
            try:
                return settings_store.value(key, home=home_path)
            except settings_store.SettingsError as exc:
                raise ValueError(str(exc)) from exc

        return cls(
            home=home_path,
            registry_path=registry_path.expanduser().resolve(),
            templates_path=templates_path,
            jurisdiction_path=jurisdiction_path.expanduser().resolve(),
            qa_runtime=str(read("qa.runtime")),
            sandbox=str(read("sandbox.mode")),
            sandbox_host=str(read("sandbox.host")),
            sandbox_image=str(read("sandbox.image")),
            sandbox_projects_root=str(read("sandbox.projects_root")),
            sandbox_network=str(read("sandbox.network")),
            sandbox_cpus=str(read("sandbox.cpus")),
            sandbox_memory=str(read("sandbox.memory")),
            sandbox_pids=int(read("sandbox.pids")),  # type: ignore[arg-type]
            sandbox_images=tuple(read("sandbox.images")),  # type: ignore[arg-type]
            sandbox_require_digest=bool(read("sandbox.require_digest")),
            sandbox_read_only=bool(read("sandbox.read_only")),
            context_window=int(read("models.context_window")),  # type: ignore[arg-type]
            model_input_price=float(read("models.input_price")),  # type: ignore[arg-type]
            model_cache_input_price=float(read("models.cache_input_price")),  # type: ignore[arg-type]
            model_output_price=float(read("models.output_price")),  # type: ignore[arg-type]
            peak_policy=str(read("models.peak_policy")),
            peak_hours=str(read("models.peak_hours")),
            timezone=str(read("runtime.timezone")),
            task_qa=bool(read("task.qa")),
            task_review=bool(read("task.review")),
            free_text_spec=bool(read("task.free_text_spec")),
            product_agent=bool(read("product.agent")),
            retry_backoff=tuple(read("task.retry_backoff")),  # type: ignore[arg-type]
        )

    @property
    def db_path(self) -> Path:
        return self.home / "ledger.sqlite3"

    @property
    def projects_dir(self) -> Path:
        return self.home / "projects"
