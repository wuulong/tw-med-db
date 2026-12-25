#!/usr/bin/env python3
"""tw-med-db 統一 Native CLI 薄層入口，轉發至 src/cli/meddb_cli.py。"""
from pathlib import Path

# --- HACP Layered Schema Hook (Dynamic Reflection) ---
def _hacp_layered_schema_hook() -> None:
    import inspect as _insp
    import json as _json
    import sys as _sys
    if len(_sys.argv) < 2 or _sys.argv[1] != "schema":
        return
    if "--json" not in _sys.argv and "-j" not in _sys.argv:
        return

    import typer as _typer

    _cli = Path(__file__).stem
    _ver = "1.0.0"
    _args = [a for a in _sys.argv[2:] if not a.startswith("-")]
    _want_all = "--all" in _sys.argv

    def _extract_typer(app_obj: _typer.Typer, prefix: str = "") -> dict:
        cmds = {}
        for cmd_info in getattr(app_obj, "registered_commands", []):
            cname = cmd_info.name or (cmd_info.callback.__name__ if cmd_info.callback else "")
            if not cname:
                continue
            full_name = f"{prefix}.{cname}" if prefix else cname
            doc = (cmd_info.help or (cmd_info.callback.__doc__ if cmd_info.callback else "") or "").strip()
            summary = doc.splitlines()[0] if doc else ""
            props, req = {}, []
            if cmd_info.callback:
                sig = _insp.signature(cmd_info.callback)
                for pname, param in sig.parameters.items():
                    ann = str(param.annotation)
                    ptype = "integer" if "int" in ann else ("number" if "float" in ann else ("boolean" if "bool" in ann else "string"))
                    props[pname] = {"type": ptype, "description": ""}
                    if param.default is _insp.Parameter.empty:
                        req.append(pname)
            cmds[full_name] = (summary, props, req)
        for grp_info in getattr(app_obj, "registered_groups", []):
            gname = grp_info.name or ""
            if grp_info.typer_instance and gname:
                full_gname = f"{prefix}.{gname}" if prefix else gname
                cmds[full_gname] = (grp_info.help or "", {}, [])
                cmds.update(_extract_typer(grp_info.typer_instance, full_gname))
        return cmds

    def _dynamic_typer_call(self, *args, **kwargs):
        _cmds = _extract_typer(self)
        if _args:
            _sub = _args[0]
            if _sub not in _cmds:
                print(_json.dumps({"error": f"找不到子命令: {_sub}", "cli": _cli}, ensure_ascii=False, indent=2))
                _sys.exit(1)
            _desc, _props, _req = _cmds[_sub]
            _ex = {"subcommand": _sub, **{rk: f"<{rk}>" for rk in _req}}
            print(_json.dumps({"cli": _cli, "subcommand": _sub, "description": _desc, "input_schema": {"type": "object", "properties": _props, "required": _req}, "example": _ex}, ensure_ascii=False, indent=2))
            _sys.exit(0)
        if _want_all:
            _all = {k: {"cli": _cli, "subcommand": k, "description": v[0], "input_schema": {"type": "object", "properties": v[1], "required": v[2]}} for k, v in _cmds.items()}
            print(_json.dumps({"cli": _cli, "version": _ver, "subcommands": _all}, ensure_ascii=False, indent=2))
            _sys.exit(0)
        print(_json.dumps({"cli": _cli, "version": _ver, "subcommands": [{"name": k, "summary": v[0]} for k, v in _cmds.items()]}, ensure_ascii=False, indent=2))
        _sys.exit(0)

    _typer.Typer.__call__ = _dynamic_typer_call
# --- End HACP Layered Schema Hook ---

_hacp_layered_schema_hook()

import runpy
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "src" / "cli"))

if __name__ == "__main__":
    runpy.run_path(str(ROOT / "src" / "cli" / "meddb_cli.py"), run_name="__main__")
