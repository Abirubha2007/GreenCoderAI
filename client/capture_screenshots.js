import puppeteer from 'puppeteer-core';
import path from 'path';
import fs from 'fs';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const targetDir = path.resolve(__dirname, '..', 'docs', 'project-report', 'figures');
if (!fs.existsSync(targetDir)) {
  fs.mkdirSync(targetDir, { recursive: true });
}

const chromePath = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const edgePath = 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe';
const executablePath = fs.existsSync(chromePath) ? chromePath : edgePath;

console.log('Using browser at:', executablePath);

async function capture() {
  const browser = await puppeteer.launch({
    executablePath,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox', '--window-size=1500,1000', '--force-device-scale-factor=1.5'],
  });

  const page = await browser.newPage();
  await page.setViewport({ width: 1440, height: 900, deviceScaleFactor: 1.5 });

  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

  try {
    // 1. Landing Page Hero
    console.log('Capturing 01_landing_page.png...');
    await page.goto('http://localhost:5173/', { waitUntil: 'networkidle0' });
    await sleep(1500);
    await page.screenshot({ path: path.join(targetDir, '01_landing_page.png') });

    // 2. Landing Page Features
    console.log('Capturing 02_landing_features.png...');
    await page.evaluate(() => {
      const el = document.getElementById('features');
      if (el) el.scrollIntoView({ behavior: 'instant' });
    });
    await sleep(800);
    await page.screenshot({ path: path.join(targetDir, '02_landing_features.png') });

    // 3. Playground Code Editor
    console.log('Capturing 03_playground_editor.png...');
    await page.goto('http://localhost:5173/playground', { waitUntil: 'networkidle0' });
    await sleep(2500); // Allow Monaco to load
    await page.screenshot({ path: path.join(targetDir, '03_playground_editor.png') });

    // 4. Playground Execution Output
    console.log('Capturing 04_playground_execution.png...');
    const runBtn = await page.$('#run-code-btn');
    if (runBtn) {
      await runBtn.click();
      await sleep(3500); // Wait for execution response
    }
    await page.screenshot({ path: path.join(targetDir, '04_playground_execution.png') });

    // 5. Code Analysis & Green Score
    console.log('Capturing 05_analysis_greenscore.png...');
    await page.goto('http://localhost:5173/analysis', { waitUntil: 'networkidle0' });
    await sleep(2500);
    const analyzeBtn = await page.$('#analyze-code-btn');
    if (analyzeBtn) {
      await analyzeBtn.click();
      await sleep(4000); // Wait for analysis results
    }
    await page.screenshot({ path: path.join(targetDir, '05_analysis_greenscore.png') });

    // 6. Green Diff Verification
    console.log('Capturing 06_greendiff_verification.png...');
    await page.goto('http://localhost:5173/green-diff', { waitUntil: 'networkidle0' });
    await sleep(3000);
    const compareBtn = await page.$('#verify-compare-btn');
    if (compareBtn) {
      await compareBtn.click();
      await sleep(4500); // Wait for execution and diff comparison
    }
    await page.screenshot({ path: path.join(targetDir, '06_greendiff_verification.png') });

    // 7. Proof Report
    console.log('Capturing 07_proof_report.png...');
    await page.goto('http://localhost:5173/proof-report', { waitUntil: 'networkidle0' });
    await sleep(2000);
    await page.screenshot({ path: path.join(targetDir, '07_proof_report.png') });

    // 8. Benchmark Results
    console.log('Capturing 08_benchmark_results.png...');
    await page.goto('http://localhost:5173/benchmark', { waitUntil: 'networkidle0' });
    await sleep(2500);
    const benchBtn = await page.$('#run-benchmark-btn');
    if (benchBtn) {
      await benchBtn.click();
      await sleep(5000); // Wait for benchmark runs
    }
    await page.screenshot({ path: path.join(targetDir, '08_benchmark_results.png') });

    // 9. Settings & Infrastructure
    console.log('Capturing 09_settings_config.png...');
    await page.goto('http://localhost:5173/settings', { waitUntil: 'networkidle0' });
    await sleep(2000);
    await page.screenshot({ path: path.join(targetDir, '09_settings_config.png') });

    console.log('All screenshots captured successfully!');
  } catch (err) {
    console.error('Error capturing screenshots:', err);
  } finally {
    await browser.close();
  }
}

capture();
