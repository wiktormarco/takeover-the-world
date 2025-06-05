"""AI Agent Deployer

This module allows convenient deployment and management of AI agents using
configuration files stored in the ``configs`` directory.

Usage:
    python ai_deployer.py list
    python ai_deployer.py start <agent_name>
    python ai_deployer.py stop <agent_name>
    python ai_deployer.py restart <agent_name>
    python ai_deployer.py status <agent_name>
    python ai_deployer.py logs <agent_name>

All log files are stored in the ``logs`` directory.
"""

import argparse
import os
import shlex
import subprocess
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional

import yaml


@dataclass
class AgentConfig:
    """Configuration of a single agent."""

    name: str
    command: str
    model_path: str
    params: List[str] = field(default_factory=list)
    resources: Dict[str, str] = field(default_factory=dict)


class Agent:
    """Represents a running agent process."""

    def __init__(self, config: AgentConfig):
        self.config = config
        self.process: Optional[subprocess.Popen] = None
        self.start_time: Optional[float] = None
        self.log_file = Path("logs") / f"{config.name}.log"

    @property
    def is_running(self) -> bool:
        return self.process is not None and self.process.poll() is None

    def _build_command(self) -> List[str]:
        base_cmd = shlex.split(self.config.command)
        return base_cmd + [self.config.model_path] + self.config.params

    def start(self) -> None:
        if self.is_running:
            print(f"Agent '{self.config.name}' is already running.")
            return
        self.log_file.parent.mkdir(parents=True, exist_ok=True)
        with self.log_file.open("ab") as log:
            cmd = self._build_command()
            print(f"Starting {self.config.name}: {' '.join(cmd)}")
            self.process = subprocess.Popen(cmd, stdout=log, stderr=log)
            self.start_time = time.time()

    def stop(self) -> None:
        if not self.is_running:
            print(f"Agent '{self.config.name}' is not running.")
            return
        print(f"Stopping {self.config.name}")
        self.process.terminate()
        self.process.wait()
        self.process = None
        self.start_time = None

    def restart(self) -> None:
        self.stop()
        self.start()

    def status(self) -> str:
        if self.is_running:
            uptime = time.time() - (self.start_time or time.time())
            return f"running (uptime {uptime:.0f}s)"
        return "stopped"

    def show_logs(self) -> None:
        if self.log_file.exists():
            with self.log_file.open() as f:
                print(f.read())
        else:
            print("No logs found.")


class AgentManager:
    """Loads agent configurations and manages their lifecycle."""

    def __init__(self, config_dir: str = "configs"):
        self.config_dir = Path(config_dir)
        self.agents: Dict[str, Agent] = {}
        self.load_configs()

    def load_configs(self) -> None:
        self.agents.clear()
        paths = list(self.config_dir.glob("*.yml")) + list(
            self.config_dir.glob("*.yaml")
        )
        for path in paths:
            with path.open() as f:
                raw = yaml.safe_load(f)
                config = AgentConfig(
                    name=raw["name"],
                    command=raw["command"],
                    model_path=raw.get("model_path", ""),
                    params=raw.get("params", []),
                    resources=raw.get("resources", {}),
                )
                self.agents[config.name] = Agent(config)

    def list_agents(self) -> None:
        for name in sorted(self.agents):
            agent = self.agents[name]
            print(f"{name}: {agent.status()}")

    def get(self, name: str) -> Agent:
        if name not in self.agents:
            raise ValueError(f"Unknown agent '{name}'")
        return self.agents[name]


def main() -> None:
    parser = argparse.ArgumentParser(description="AI Agent Deployer")
    sub = parser.add_subparsers(dest="cmd")

    sub.add_parser("list", help="List available agents")

    p_start = sub.add_parser("start", help="Start agent")
    p_start.add_argument("name")

    p_stop = sub.add_parser("stop", help="Stop agent")
    p_stop.add_argument("name")

    p_restart = sub.add_parser("restart", help="Restart agent")
    p_restart.add_argument("name")

    p_status = sub.add_parser("status", help="Show status of agent")
    p_status.add_argument("name")

    p_logs = sub.add_parser("logs", help="Show logs of agent")
    p_logs.add_argument("name")

    args = parser.parse_args()
    manager = AgentManager()

    if args.cmd == "list":
        manager.list_agents()
    elif args.cmd == "start":
        manager.get(args.name).start()
    elif args.cmd == "stop":
        manager.get(args.name).stop()
    elif args.cmd == "restart":
        manager.get(args.name).restart()
    elif args.cmd == "status":
        agent = manager.get(args.name)
        print(f"Agent '{agent.config.name}' is {agent.status()}")
    elif args.cmd == "logs":
        manager.get(args.name).show_logs()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
