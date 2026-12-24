#!/usr/bin/env node
/**
 * skill-video · scripts/check-video-env.mjs
 * Kiểm tra 0-dependency các thành phần cần thiết để render video MP4 & audio -14 LUFS.
 * Không tự ý cài đặt gói hay tải repo khi chưa có sự đồng ý của người dùng.
 */

import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { spawnSync } from "node:child_process";

const CANDIDATE_BROWSERS = {
  darwin: [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Google Chrome Canary.app/Contents/MacOS/Google Chrome Canary",
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
  ],
  linux: [
    "/usr/bin/google-chrome",
    "/usr/bin/google-chrome-stable",
    "/usr/bin/chromium",
    "/usr/bin/chromium-browser",
    "/snap/bin/chromium",
  ],
  win32: [
    path.join(process.env["PROGRAMFILES"] || "C:\\Program Files", "Google\\Chrome\\Application\\chrome.exe"),
    path.join(process.env["PROGRAMFILES(X86)"] || "C:\\Program Files (x86)", "Google\\Chrome\\Application\\chrome.exe"),
    path.join(process.env["LOCALAPPDATA"] || "", "Google\\Chrome\\Application\\chrome.exe"),
    path.join(process.env["PROGRAMFILES"] || "C:\\Program Files", "Microsoft\\Edge\\Application\\msedge.exe"),
  ],
};

function whichBin(name) {
  const cmd = process.platform === "win32" ? "where" : "which";
  const res = spawnSync(cmd, [name], { encoding: "utf-8" });
  if (res.status === 0) {
    return res.stdout.trim().split(/\r?\n/)[0] || null;
  }
  return null;
}

function findBrowser() {
  if (process.env.CHROME_PATH && fs.existsSync(process.env.CHROME_PATH)) {
    return process.env.CHROME_PATH;
  }
  const list = CANDIDATE_BROWSERS[process.platform] || [];
  return list.find((p) => p && fs.existsSync(p)) || null;
}

function findExplainerRoot() {
  const candidates = [
    process.env.EXPLAINER_ROOT,
    path.join(os.homedir(), ".cache", "doorlessai", "explainer-video"),
  ].filter(Boolean);

  for (const dir of candidates) {
    const hasStage = fs.existsSync(path.join(dir, "core", "runtime", "stage.js"));
    const hasThree = fs.existsSync(path.join(dir, "node_modules", "three"));
    const hasPlaywright = fs.existsSync(path.join(dir, "node_modules", "playwright-core"));
    if (hasStage) {
      return { dir, hasStage, hasThree, hasPlaywright, ready: hasStage && hasThree && hasPlaywright };
    }
  }
  return { dir: null, hasStage: false, hasThree: false, hasPlaywright: false, ready: false };
}

function checkPythonPackages() {
  const pyBin = process.env.EXPLAINER_PYTHON || process.env.PYTHON || (whichBin("python3") ? "python3" : whichBin("python"));
  if (!pyBin) return { pythonBin: null, numpy: false, scipy: false, pil: false, edgeTts: false };

  const probe = `
import importlib.util, json
mods = {"numpy": "numpy", "scipy": "scipy", "pil": "PIL", "edgeTts": "edge_tts"}
print(json.dumps({k: importlib.util.find_spec(v) is not None for k, v in mods.items()}))
`;
  const res = spawnSync(pyBin, ["-c", probe], { encoding: "utf-8" });
  if (res.status !== 0) {
    return { pythonBin: pyBin, numpy: false, scipy: false, pil: false, edgeTts: false };
  }
  try {
    return { pythonBin: pyBin, ...JSON.parse(res.stdout.trim()) };
  } catch {
    return { pythonBin: pyBin, numpy: false, scipy: false, pil: false, edgeTts: false };
  }
}

const asJson = process.argv.includes("--json");
const ffmpegPath = whichBin("ffmpeg");
const ffprobePath = whichBin("ffprobe");
const browserPath = findBrowser();
const engine = findExplainerRoot();
const py = checkPythonPackages();

const missing = [];
if (!browserPath) missing.push("chrome-or-chromium");
if (!ffmpegPath) missing.push("ffmpeg");
if (!ffprobePath) missing.push("ffprobe");
if (!py.pythonBin) missing.push("python3");
if (!py.numpy) missing.push("python:numpy");
if (!py.scipy) missing.push("python:scipy");
if (!py.pil) missing.push("python:Pillow");
if (!engine.ready) missing.push("explainer-video-engine($EXPLAINER_ROOT)");

const readyModeA = missing.length === 0;

const report = {
  readyModeA,
  status: readyModeA ? "READY_FULL_MP4" : "HTML_ONLY_OR_MISSING_DEPS",
  nodeVersion: process.version,
  browserPath,
  ffmpegPath,
  ffprobePath,
  python: py,
  engine,
  optionalMissing: py.edgeTts ? [] : ["python:edge-tts (tùy chọn, có offline fallback)"],
  missing,
};

if (asJson) {
  console.log(JSON.stringify(report, null, 2));
} else {
  console.log(`=== KIỂM TRA MÔI TRƯỜNG SKILL-VIDEO ===`);
  console.log(`Trạng thái Chế độ A (Render MP4 + Audio -14 LUFS): ${readyModeA ? "READY" : "CHƯA ĐỦ ĐIỀU KIỆN"}`);
  console.log(`- Node.js: ${report.nodeVersion}`);
  console.log(`- Trình duyệt (Chrome/Chromium/Edge): ${browserPath || "KHÔNG TÌM THẤY"}`);
  console.log(`- ffmpeg: ${ffmpegPath || "CHƯA CÀI"}`);
  console.log(`- ffprobe: ${ffprobePath || "CHƯA CÀI"}`);
  console.log(`- Python3: ${py.pythonBin || "CHƯA CÀI"} | numpy=${py.numpy}, scipy=${py.scipy}, Pillow=${py.pil}, edge-tts=${py.edgeTts}`);
  console.log(`- Engine ($EXPLAINER_ROOT): ${engine.dir || "CHƯA CÓ"} (stage=${engine.hasStage}, three=${engine.hasThree}, playwright=${engine.hasPlaywright})`);
  if (!readyModeA) {
    console.log(`\nThành phần còn thiếu: ${missing.join(", ")}`);
    console.log(`Lưu ý: Có thể chạy Chế độ B (xuất kịch bản + HTML5 Canvas/SVG mở trực tiếp trên trình duyệt) hoặc hỏi người dùng trước khi cài các phần còn thiếu.`);
  }
}

process.exit(readyModeA ? 0 : 10);
