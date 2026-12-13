from __future__ import annotations

import argparse
import configparser
import shlex
import shutil
import subprocess
import sys
import time
from dataclasses import dataclass
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent

# =============================================================================
# Packaging settings
# =============================================================================
# 开发人员通常只需要改这里，然后直接运行：
#
#     python .\Installer.py
#
# BUILD_MODE:
#   "onefile"    -> 输出单个 exe
#   "standalone" -> 输出一个包含 exe 和依赖文件的文件夹
BUILD_MODE = "standalone"

APP_NAME = "APAS"
ENTRY_FILE = "Torque_Adj_V3.py"
SPEC_FILE = "pysidedeploy.spec"
DIST_DIR = "dist"
ICON_FILE = "GUI_Files/icons/icon_Stronkin_2.ico"

# 如果 VS Code 当前解释器不是打包用解释器，可以在这里指定 Python 3.13.11
# 的打包环境。保持 None 时使用当前运行 Installer.py 的 Python。
#
# 例如：
# PACKAGING_PYTHON = r"D:\Anaconda\envs\APAS\python.exe"
PACKAGING_PYTHON = r"D:\Anaconda\envs\APAS\python.exe"

# 是否只生成/更新 pysidedeploy.spec，不执行真正打包。
INIT_ONLY = False

# 是否只打印 Nuitka 命令，不真正编译。
DRY_RUN = False

# 是否保留 Nuitka 中间文件。
KEEP_DEPLOYMENT_FILES = False

# 是否显示更详细的 pyside6-deploy 输出。
VERBOSE = False

# Windows 控制台模式：
#   "force"   -> 显示控制台，适合调试启动失败 traceback
#   "disable" -> 不显示控制台，适合最终发布
WINDOWS_CONSOLE_MODE = "force"

# 是否向 pyside6-deploy 传入 -f，通常保持 True。
FORCE = True

# 是否在打包前检查当前 Python / Nuitka 是否存在已知不兼容。
CHECK_NUITKA_COMPATIBILITY = True

# Python 3.13 + 当前 Nuitka 在 Windows 上需要使用 MSVC 后端编译。
# 保持 True 会自动传入 Nuitka 参数：--msvc=latest
USE_MSVC_LATEST = True

# Windows + Python 3.13 打包前检查 Visual Studio C++ Build Tools。
CHECK_MSVC_TOOLS = True

# Conda on Windows can keep ctypes dependencies outside the executable folder.
# Copy them next to the standalone exe to avoid Nuitka IMPORT_HARD_CTYPES failures.
COPY_CONDA_CTYPES_DEPENDENCIES = True

# 当前 Nuitka 2.7.x 不支持 Python 3.14。若以后你已经安装了支持
# Python 3.14 的 Nuitka，可以先把这里改成 True 跳过这条保护。
ALLOW_PYTHON_314_NUITKA_BUILD = False

# 是否使用下面 DEFAULT_INCLUDE_ITEMS。若设为 False，只会打包 EXTRA_INCLUDE_ITEMS。
USE_DEFAULT_INCLUDE_ITEMS = True

# 运行时用普通文件路径读取的资源放这里。Python 模块会由
# pyside6-deploy/Nuitka 自动分析，不需要写到这个列表。
#
# 写法：
#   "源路径"
#   "源路径=打包后路径"
#
# 开发时可以直接注释不想打包的行。
DEFAULT_INCLUDE_ITEMS = [
    "GUI_Files/qss",
    "GUI_Files/gif",
    "GUI_Files/icons",
    "language",
]

# 项目新增资源时，优先加在这里。
EXTRA_INCLUDE_ITEMS = [
    # "config/default.json=config/default.json",
    # "data",
]

# 也可以把要打包的文件列表写进一个文本文件，每行一个 SOURCE[=TARGET]。
INCLUDE_LIST_FILE = None

# 想从 DEFAULT_INCLUDE_ITEMS 中排除某项时写这里。
EXCLUDE_DEFAULT_INCLUDE_ITEMS = [
    # "GUI_Files/icons",
]

# 额外传给 Nuitka 的参数。
EXTRA_NUITKA_ARGS = [
    # "--msvc=latest" 会由 USE_MSVC_LATEST 自动添加。
    # "--include-package=some_package",
    # "--nofollow-import-to=unused_package",
]

# 额外 Qt 模块，例如 ["Network", "Svg"]。
EXTRA_QT_MODULES = [
    # "Network",
]

# pyside6-deploy 搜索项目文件时忽略的目录，避免误扫构建产物和敏感文件。
USE_DEFAULT_IGNORE_DIRS = True
DEFAULT_IGNORE_DIRS = [
    ".git",
    ".venv",
    "venv",
    "env",
    "__pycache__",
    "build",
    "dist",
    "License/.license_private",
    "License/issued_licenses",
]
EXTRA_IGNORE_DIRS = [
    # "large_test_data",
]

@dataclass(frozen=True)
class IncludeItem:
    source: Path
    target: Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Build this PySide6 project into a Windows executable with "
            "pyside6-deploy."
        )
    )
    parser.add_argument(
        "--mode",
        choices=("onefile", "standalone"),
        default=BUILD_MODE,
        help=(
            "Build style: onefile creates one exe; standalone creates an "
            f"application directory. Default: {BUILD_MODE}."
        ),
    )
    parser.add_argument(
        "--entry",
        default=ENTRY_FILE,
        help=f"Main Python entry file. Default: {ENTRY_FILE}.",
    )
    parser.add_argument(
        "--name",
        default=APP_NAME,
        help=f"Application/executable name. Default: {APP_NAME}.",
    )
    parser.add_argument(
        "--icon",
        default=ICON_FILE,
        help="Windows .ico file used as the executable icon.",
    )
    parser.add_argument(
        "--dist-dir",
        default=DIST_DIR,
        help="Output directory used by pyside6-deploy.",
    )
    parser.add_argument(
        "--spec",
        default=SPEC_FILE,
        help="Path to pysidedeploy.spec.",
    )
    parser.add_argument(
        "--include",
        action="append",
        default=[],
        metavar="SOURCE[=TARGET]",
        help=(
            "Extra file or directory to bundle. Repeat this option as needed. "
            "TARGET is the path inside the packaged app; when omitted, the "
            "project-relative SOURCE path is used."
        ),
    )
    parser.add_argument(
        "--include-list",
        default=INCLUDE_LIST_FILE,
        metavar="FILE",
        help=(
            "Text file containing one include item per line. Blank lines and "
            "lines beginning with # are ignored. Each line uses SOURCE[=TARGET]."
        ),
    )
    parser.set_defaults(use_default_includes=USE_DEFAULT_INCLUDE_ITEMS)
    parser.add_argument(
        "--exclude-default",
        action="append",
        default=[],
        metavar="PATH",
        help=(
            "Remove one default include path, for example "
            "--exclude-default GUI_Files/icons."
        ),
    )
    parser.add_argument(
        "--extra-nuitka-arg",
        action="append",
        default=[],
        metavar="ARG",
        help="Additional raw Nuitka option. Repeat for multiple arguments.",
    )
    parser.add_argument(
        "--extra-module",
        action="append",
        default=[],
        metavar="QT_MODULE",
        help=(
            "Extra Qt module passed to pyside6-deploy, such as Network. "
            "Repeat for multiple modules."
        ),
    )
    parser.add_argument(
        "--extra-ignore-dir",
        action="append",
        default=[],
        metavar="DIR",
        help=(
            "Extra project directory name ignored by pyside6-deploy while "
            "searching project files. Repeat for multiple directories."
        ),
    )
    parser.set_defaults(use_default_ignore_dirs=USE_DEFAULT_IGNORE_DIRS)
    parser.set_defaults(
        init_only=INIT_ONLY,
        dry_run=DRY_RUN,
        keep_deployment_files=KEEP_DEPLOYMENT_FILES,
        verbose=VERBOSE,
        force=FORCE,
    )
    return parser.parse_args()


def resolve_project_path(value: str | Path) -> Path:
    path = Path(value)
    if not path.is_absolute():
        path = PROJECT_ROOT / path
    return path.resolve()


def relative_for_spec(path: Path) -> str:
    try:
        relative = path.resolve().relative_to(PROJECT_ROOT)
        return relative.as_posix()
    except ValueError:
        return path.resolve().as_posix()


def normalize_target(path: Path) -> str:
    return path.as_posix().replace("\\", "/").lstrip("/")


def run_command(command: list[str]) -> None:
    printable = subprocess.list2cmdline(command)
    print(f"\n> {printable}\n")
    subprocess.run(command, cwd=PROJECT_ROOT, check=True)


def run_command_capture(command: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        command,
        cwd=PROJECT_ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )


def find_vcvars64_path() -> Path | None:
    vswhere = Path(r"C:\Program Files (x86)\Microsoft Visual Studio\Installer\vswhere.exe")
    vs_installation = None
    if vswhere.exists():
        result = run_command_capture([
            str(vswhere), "-latest", "-products", "*", "-requires",
            "Microsoft.VisualStudio.Component.VC.Tools.x86.x64", "-property", "installationPath",
        ])
        if result.returncode == 0:
            paths = result.stdout.strip().splitlines()
            if paths:
                vs_installation = paths[0].strip()
    candidates: list[Path] = []

    if vs_installation:
        candidates.append(
            Path(vs_installation) / "VC" / "Auxiliary" / "Build" / "vcvars64.bat"
        )

    for root in (
        Path(r"C:\Program Files\Microsoft Visual Studio"),
        Path(r"C:\Program Files (x86)\Microsoft Visual Studio"),
    ):
        if root.exists():
            candidates.extend(root.glob(r"*\*\VC\Auxiliary\Build\vcvars64.bat"))

    for candidate in candidates:
        if candidate.exists():
            return candidate
    return None


def command_available_after_vcvars(command_name: str) -> bool:
    vcvars64 = find_vcvars64_path()
    if vcvars64 is None:
        return False

    result = subprocess.run(
        f'cmd.exe /d /c call "{vcvars64}" >nul && where {command_name}',
        cwd=PROJECT_ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )
    return result.returncode == 0


def main() -> int:
    if PACKAGING_PYTHON:
        packaging_python = resolve_project_path(PACKAGING_PYTHON)
        current_python = Path(sys.executable).resolve()
        if packaging_python != current_python:
            if not packaging_python.exists():
                raise FileNotFoundError(f"PACKAGING_PYTHON does not exist: {packaging_python}")
            command = [str(packaging_python), str(Path(__file__).resolve()), *sys.argv[1:]]
            print("Relaunching with packaging Python:")
            print(f"  {packaging_python}")
            completed = subprocess.run(command, cwd=PROJECT_ROOT, check=False)
            raise SystemExit(completed.returncode)
    args = parse_args()

    entry_file = resolve_project_path(args.entry)
    icon_file = resolve_project_path(args.icon)
    dist_dir = resolve_project_path(args.dist_dir)
    spec_file = resolve_project_path(args.spec)
    raw_items: list[str] = []

    if args.use_default_includes:
        excluded = {
            normalize_target(Path(item))
            for item in [*EXCLUDE_DEFAULT_INCLUDE_ITEMS, *args.exclude_default]
        }
        for default_name in DEFAULT_INCLUDE_ITEMS:
            if default_name not in excluded:
                raw_items.append(default_name)

    raw_items.extend(EXTRA_INCLUDE_ITEMS)
    path = args.include_list
    items: list[str] = []
    if path:
        include_file = resolve_project_path(path)
        if not include_file.exists():
            raise FileNotFoundError(f"Include list does not exist: {include_file}")
        for line in include_file.read_text(encoding="utf-8").splitlines():
            item = line.strip()
            if item and not item.startswith("#"):
                items.append(item)
    listed_items = items
    raw_items.extend(listed_items)
    raw_items.extend(args.include)

    seen: set[tuple[str, str]] = set()
    items: list[IncludeItem] = []
    for raw_item in raw_items:
        raw_item = raw_item.strip()
        if not raw_item:
            raise ValueError("Empty include item is not allowed.")

        if "=" in raw_item:
            raw_source, raw_target = raw_item.split("=", 1)
            source = resolve_project_path(raw_source.strip())
            target = Path(raw_target.strip())
        else:
            source = resolve_project_path(raw_item)
            try:
                target = source.relative_to(PROJECT_ROOT)
            except ValueError:
                target = Path(source.name)

        item = IncludeItem(source=source, target=Path(normalize_target(target)))
        key = (str(item.source).lower(), normalize_target(item.target).lower())
        if key not in seen:
            seen.add(key)
            items.append(item)

    include_items = items

    missing: list[Path] = []

    if not entry_file.exists():
        missing.append(entry_file)

    if icon_file and not icon_file.exists():
        missing.append(icon_file)

    for item in include_items:
        if not item.source.exists():
            missing.append(item.source)

    if missing:
        formatted = "\n".join(f"  - {path}" for path in missing)
        raise FileNotFoundError(f"These packaging paths do not exist:\n{formatted}")
    dist_dir.mkdir(parents=True, exist_ok=True)
    (PROJECT_ROOT / "deployment").mkdir(parents=True, exist_ok=True)

    deploy_command = shutil.which("pyside6-deploy")
    if not deploy_command:
        scripts_dir = Path(sys.executable).resolve().parent / "Scripts"
        candidate = scripts_dir / "pyside6-deploy.exe"
        if not candidate.exists():
            raise RuntimeError(
                "pyside6-deploy was not found. Install PySide6 in this Python "
                "environment first, for example: python -m pip install PySide6"
            )
        deploy_command = str(candidate)
    if CHECK_NUITKA_COMPATIBILITY:
        result = run_command_capture([sys.executable, "-m", "nuitka", "--version"])
        output = result.stdout.strip()
        if result.returncode != 0:
            raise RuntimeError(
                "Unable to run Nuitka in the current Python environment.\n"
                f"Command: {subprocess.list2cmdline([sys.executable, '-m', 'nuitka', '--version'])}\n"
                f"Output:\n{output}"
            )
        nuitka_version_text = output.splitlines()[0].strip()
        version_text = nuitka_version_text
        digits: list[int] = []
        current = ""
        for character in version_text:
            if character.isdigit():
                current += character
                continue
            if current:
                digits.append(int(current))
                current = ""
            if digits and character != ".":
                break
        if current:
            digits.append(int(current))
        nuitka_version = tuple(digits)
        python_version = sys.version_info[:3]

        print("Environment")
        print(f"  Python : {sys.version.split()[0]}")
        print(f"  Nuitka : {nuitka_version_text}")

        if (
            python_version >= (3, 14)
            and not ALLOW_PYTHON_314_NUITKA_BUILD
            and nuitka_version < (2, 8)
        ):
            raise RuntimeError(
                "Nuitka in this environment does not support Python 3.14 yet.\n"
                "Your log shows Nuitka stops with: Python version '3.14' is not "
                "supported by Nuitka '2.7.11'.\n\n"
                "Recommended fix:\n"
                "  1. Create/use a Python 3.13 environment for packaging.\n"
                "  2. Install the same project dependencies there, especially PySide6.\n"
                "  3. Run Installer.py with that Python 3.13 interpreter.\n\n"
                "Alternative:\n"
                "  Upgrade Nuitka in this environment after a version supporting "
                "Python 3.14 is available, then set "
                "ALLOW_PYTHON_314_NUITKA_BUILD = True if this guard is still too strict."
            )
    if CHECK_MSVC_TOOLS and sys.platform == "win32" and USE_MSVC_LATEST:
        cl_path = shutil.which("cl.exe")
        dumpbin_path = shutil.which("dumpbin.exe")
        vcvars64 = find_vcvars64_path()
        if cl_path:
            print(f"  MSVC   : {cl_path}")
            if dumpbin_path:
                print(f"  dumpbin: {dumpbin_path}")
        elif vcvars64 and command_available_after_vcvars("cl.exe"):
            print(f"  MSVC   : will activate {vcvars64}")
            if command_available_after_vcvars("dumpbin.exe"):
                print("  dumpbin: available after MSVC activation")
        else:
            raise RuntimeError(
                "MSVC C/C++ compiler was not found.\n"
                "Python 3.13 on Windows currently requires Nuitka to compile with MSVC; "
                "MinGW is not a usable workaround for this Python version.\n\n"
                "Install Visual Studio Build Tools 2022, then select:\n"
                "  - Desktop development with C++\n"
                "  - MSVC v143 C++ build tools\n"
                "  - Windows 10 SDK or Windows 11 SDK\n\n"
                "After installation, run Installer.py again. The installer script will "
                "activate vcvars64.bat automatically when it can find it."
            )
    app_name = args.name
    force = args.force
    if not spec_file.exists():
        command = [deploy_command, relative_for_spec(entry_file), "--init", "--name", app_name]
        if force:
            command.append("-f")
        run_command(command)
        if not spec_file.exists():
            default_created_spec = PROJECT_ROOT / "pysidedeploy.spec"
            if spec_file != default_created_spec and default_created_spec.exists():
                shutil.copyfile(default_created_spec, spec_file)
            else:
                raise RuntimeError(f"pyside6-deploy did not create the expected spec file: {spec_file}")
    app_name = args.name
    mode = args.mode
    extra_nuitka_args = [*EXTRA_NUITKA_ARGS, *args.extra_nuitka_arg]
    config = configparser.ConfigParser()
    config.optionxform = str
    config.read(spec_file, encoding="utf-8")

    for section in ("app", "python", "qt", "nuitka"):
        if not config.has_section(section):
            config.add_section(section)

    config["app"]["title"] = app_name
    config["app"]["project_dir"] = relative_for_spec(PROJECT_ROOT)
    config["app"]["input_file"] = relative_for_spec(entry_file)
    config["app"]["exec_directory"] = relative_for_spec(dist_dir)
    config["app"]["icon"] = relative_for_spec(icon_file)

    config["python"]["python_path"] = sys.executable

    config["nuitka"]["mode"] = mode
    include_args = []
    for item in include_items:
        source = relative_for_spec(item.source)
        target = normalize_target(item.target)
        if item.source.is_dir():
            include_args.append(f"--include-data-dir={source}={target}")
        else:
            include_args.append(f"--include-data-files={source}={target}")
    compiler_args = list(extra_nuitka_args)
    has_compiler_arg = any(
        arg == "--msvc" or arg.startswith("--msvc=")
        or arg == "--mingw64" or arg.startswith("--mingw64=")
        for arg in compiler_args
    )
    if USE_MSVC_LATEST and sys.platform == "win32" and not has_compiler_arg:
        compiler_args.insert(0, "--msvc=latest")
    config["nuitka"]["extra_args"] = shlex.join(
        [
            "--quiet",
            f"--windows-console-mode={WINDOWS_CONSOLE_MODE}",
            *include_args,
            *compiler_args,
        ]
    )

    with spec_file.open("w", encoding="utf-8", newline="\n") as file:
        config.write(file)

    app_name = args.name
    mode = args.mode
    print("Packaging configuration")
    print(f"  App name : {app_name}")
    print(f"  Mode     : {mode}")
    print(f"  Spec     : {spec_file}")
    print(f"  Output   : {dist_dir}")
    print("  Includes :")
    for item in include_items:
        print(f"    - {relative_for_spec(item.source)} -> {normalize_target(item.target)}")

    if args.init_only:
        print("\nSpec file updated. Build skipped because --init-only was used.")
        return 0

    command = [deploy_command, "-c", relative_for_spec(spec_file)]
    ignored_dirs: list[str] = []

    if args.force:
        command.append("-f")
    if args.verbose:
        command.append("--verbose")
    if args.dry_run:
        command.append("--dry-run")
    if args.keep_deployment_files:
        command.append("--keep-deployment-files")
    extra_modules = [*EXTRA_QT_MODULES, *args.extra_module]
    if extra_modules:
        command.extend(["--extra-modules", ",".join(extra_modules)])
    if args.use_default_ignore_dirs:
        ignored_dirs.extend(DEFAULT_IGNORE_DIRS)
    ignored_dirs.extend(EXTRA_IGNORE_DIRS)
    ignored_dirs.extend(args.extra_ignore_dir)
    if ignored_dirs:
        command.extend(["--extra-ignore-dirs", ",".join(ignored_dirs)])

    build_started_at = time.time()
    if USE_MSVC_LATEST and sys.platform == "win32":
        vcvars64 = find_vcvars64_path()
        if vcvars64 is None:
            run_command(command)
        else:
            printable = subprocess.list2cmdline(command)
            batch_command = f'cmd.exe /d /c call "{vcvars64}" && {printable}'
            print(f"\n> {batch_command}\n")
            subprocess.run(batch_command, cwd=PROJECT_ROOT, check=True)
    else:
        run_command(command)
    if args.dry_run:
        print("\nDry run finished. No executable was created.")
        return 0

    started_at = build_started_at
    search_roots = [
        dist_dir,
        PROJECT_ROOT / "deployment",
    ]
    executables: list[Path] = []
    earliest_valid_mtime = started_at - 2.0

    for root in search_roots:
        if not root.exists():
            continue
        for executable in root.rglob("*.exe"):
            try:
                if executable.stat().st_mtime >= earliest_valid_mtime:
                    executables.append(executable)
            except OSError:
                continue

    executables = sorted(set(executables))
    if not executables:
        raise RuntimeError(
            "pyside6-deploy finished without creating a new exe.\n"
            "This can happen because pyside6-deploy sometimes reports success "
            "even after Nuitka failed. Please check the Nuitka error above. "
            "For Python 3.13 on Windows, make sure MSVC is installed and "
            "USE_MSVC_LATEST remains True."
        )
    copied_dependencies = []
    if COPY_CONDA_CTYPES_DEPENDENCIES and sys.platform == "win32" and args.mode == "standalone":
        env_root = Path(sys.executable).resolve().parent
        sources = [
            env_root / "DLLs" / "_ctypes.pyd",
            *sorted((env_root / "Library" / "bin").glob("ffi*.dll")),
        ]
        sources = [source for source in sources if source.exists()]
        if not sources:
            print(
                "\nNo Conda ctypes dependencies were found to copy. "
                "If the exe reports IMPORT_HARD_CTYPES, check the packaging Python."
            )
        else:
            copied: list[Path] = []
            target_dirs = sorted({executable.parent for executable in executables})
            for target_dir in target_dirs:
                for source in sources:
                    destination = target_dir / source.name
                    if source.resolve() == destination.resolve():
                        continue
                    shutil.copy2(source, destination)
                    copied.append(destination)

            copied_dependencies = copied
    if copied_dependencies:
        print("\nCopied Conda ctypes runtime dependencies:")
        for dependency in copied_dependencies:
            print(f"  - {dependency}")

    print("\nBuild finished. Generated executable:")
    for executable in executables:
        print(f"  - {executable}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as error:
        print(f"\nPackaging failed: {error}", file=sys.stderr)
        raise SystemExit(1)
