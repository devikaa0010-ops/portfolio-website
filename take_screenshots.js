const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

const EDGE_PATH = "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe";
const PORT = 9222;

function sleep(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}

async function sendCdp(ws, method, params = {}) {
  return new Promise((resolve, reject) => {
    const id = Math.floor(Math.random() * 1000000);
    const handler = (event) => {
      const data = JSON.parse(event.data);
      if (data.id === id) {
        ws.removeEventListener('message', handler);
        if (data.error) reject(data.error);
        else resolve(data.result);
      }
    };
    ws.addEventListener('message', handler);
    ws.send(JSON.stringify({ id, method, params }));
  });
}

async function capture(pageUrl, outputFile, width, height, isMobile) {
  // Create a new tab
  const createRes = await fetch(`http://127.0.0.1:${PORT}/json/new?${encodeURIComponent(pageUrl)}`, { method: 'PUT' });
  const tab = await createRes.json();
  const ws = new WebSocket(tab.webSocketDebuggerUrl);

  await new Promise((res, rej) => {
    ws.addEventListener('open', res);
    ws.addEventListener('error', rej);
  });

  await sendCdp(ws, 'Page.enable');
  await sendCdp(ws, 'Emulation.setDeviceMetricsOverride', {
    width: width,
    height: height,
    deviceScaleFactor: 1,
    mobile: isMobile,
    screenOrientation: { angle: 0, type: 'portraitPrimary' }
  });

  await sleep(1000);

  const screenshot = await sendCdp(ws, 'Page.captureScreenshot', {
    format: 'png',
    clip: {
      x: 0,
      y: 0,
      width: width,
      height: height,
      scale: 1
    }
  });

  const buffer = Buffer.from(screenshot.data, 'base64');
  fs.writeFileSync(outputFile, buffer);
  console.log(`Saved screenshot: ${outputFile} (${width}x${height})`);

  await sendCdp(ws, 'Page.close');
  ws.close();
}

async function main() {
  const screenshotsDir = path.join(__dirname, 'screenshots');
  if (!fs.existsSync(screenshotsDir)) {
    fs.mkdirSync(screenshotsDir, { recursive: true });
  }

  // Launch Edge in background
  const edgeProc = spawn(EDGE_PATH, [
    '--headless=new',
    '--disable-gpu',
    `--remote-debugging-port=${PORT}`,
    '--no-first-run',
    '--no-default-browser-check',
    'about:blank'
  ], { stdio: 'ignore' });

  // Wait for remote debugging to be ready
  let ready = false;
  for (let i = 0; i < 20; i++) {
    try {
      const res = await fetch(`http://127.0.0.1:${PORT}/json/version`);
      if (res.ok) {
        ready = true;
        break;
      }
    } catch (e) {
      await sleep(300);
    }
  }

  if (!ready) {
    console.error('Edge debugging port not ready');
    edgeProc.kill();
    process.exit(1);
  }

  const tasks = [
    // Desktop View (>1024px, 1280px wide)
    {
      url: `file:///${path.join(__dirname, 'index.html').replace(/\\/g, '/')}`,
      out: path.join(screenshotsDir, 'desktop_home.png'),
      w: 1280,
      h: 850,
      m: false
    },
    {
      url: `file:///${path.join(__dirname, 'projects.html').replace(/\\/g, '/')}`,
      out: path.join(screenshotsDir, 'desktop_projects.png'),
      w: 1280,
      h: 920,
      m: false
    },
    {
      url: `file:///${path.join(__dirname, 'contact.html').replace(/\\/g, '/')}`,
      out: path.join(screenshotsDir, 'desktop_contact.png'),
      w: 1280,
      h: 850,
      m: false
    },

    // Mobile View (<480px, 375px wide standard iPhone / mobile screen)
    {
      url: `file:///${path.join(__dirname, 'index.html').replace(/\\/g, '/')}`,
      out: path.join(screenshotsDir, 'mobile_home.png'),
      w: 375,
      h: 812,
      m: true
    },
    {
      url: `file:///${path.join(__dirname, 'projects.html').replace(/\\/g, '/')}`,
      out: path.join(screenshotsDir, 'mobile_projects.png'),
      w: 375,
      h: 900,
      m: true
    },
    {
      url: `file:///${path.join(__dirname, 'contact.html').replace(/\\/g, '/')}`,
      out: path.join(screenshotsDir, 'mobile_contact.png'),
      w: 375,
      h: 1050,
      m: true
    }
  ];

  for (const task of tasks) {
    await capture(task.url, task.out, task.w, task.h, task.m);
  }

  edgeProc.kill();
  console.log('All screenshots captured successfully!');
}

main().catch(err => {
  console.error('Error during screenshot capture:', err);
  process.exit(1);
});
