<h1>A light Arabic desktop that runs on old machines</h1>

<p style="font-size:19px;color:#cfe0d6">Built on Alpine Linux 3.25 with the LXQt desktop. It boots from a USB stick into a full Arabic desktop, needs less than 300 MB of memory, and installs to the disk from the disc itself with no network.</p>

<p><a class="btn primary" href="#download">Download 1.0.0</a> &nbsp; <a class="btn ghost" href="install.html">How to install</a></p>

<div class="two">
  <div class="card"><h3>Light, measured</h3><p>The live session used 268 to 279 MiB in a 714 MiB machine. The installed system used 235.77 MiB in a 739 MiB machine. Both figures were printed by fastfetch inside the running system, not estimated.</p></div>
  <div class="card"><h3>Arabic from the first screen</h3><p>The session, the login screen, the store and the wallpaper are Arabic and right to left, with Noto Arabic, Kufi and Naskh fonts installed.</p></div>
</div>

<h2>Screenshots</h2>
<p>Every picture is from the 1.0.0 image itself, from the live session and from the installed system.</p>

<div class="shots">
<figure><img src="img/greeter.jpg" alt="Arabic login screen"><figcaption><b>The login screen</b>The green Arabic calligraphy wallpaper, the Arabic heading, and the language keys at the bottom.</figcaption></figure>
<figure><img src="img/desktop.jpg" alt="Desktop with fastfetch"><figcaption><b>The live desktop</b>fastfetch reading 235 MiB of 739 MiB, with Arabic icon names.</figcaption></figure>
<figure><img src="img/store.jpg" alt="The application store"><figcaption><b>The store</b>The full program list right to left, with each program's state and Arabic confirm buttons.</figcaption></figure>
<figure><img src="img/installed.jpg" alt="Installed system with Firefox"><figcaption><b>After installing</b>The install confirmation in Arabic, Firefox on the network, and a terminal showing the system figures.</figcaption></figure>
</div>

<h2 id="download">Download 1.0.0</h2>
<p>One ISO per architecture. If you do not know which your machine is, start with 64-bit; if it does not boot, use the 32-bit image. <a href="guide.html">Which one do I need?</a></p>

<div class="rel">
<h3>1.0.0 — 64-bit</h3>
<p style="color:#9db3a8;font-size:14px;margin:0 0 12px">antarlinuxos-3.25-x86_64.iso · 2.13 GB (2,128,625,664 bytes) · x86_64</p>
<p><a class="btn primary" href="https://archive.org/download/antarlinuxos-1.0.0/antarlinuxos-3.25-x86_64.iso">Direct download</a> &nbsp; <a class="btn ghost" href="https://archive.org/download/antarlinuxos-1.0.0/SHA256SUMS">SHA256SUMS</a></p>
<p style="font-size:13px;color:#9db3a8;margin:12px 0 4px">SHA-256</p>
<code>badd98394a48ed533746cc63dfcfb8ceb4d65c988d8b8a9d8c28c39b5c55ae10</code>
</div>

<div class="rel">
<h3>1.0.0 — 32-bit</h3>
<p style="color:#9db3a8;font-size:14px;margin:0 0 12px">antarlinuxos-3.25-x86.iso · 1.94 GB (1,940,455,424 bytes) · x86</p>
<p><a class="btn primary" href="https://archive.org/download/antarlinuxos-1.0.0/antarlinuxos-3.25-x86.iso">Direct download</a> &nbsp; <a class="btn ghost" href="https://archive.org/download/antarlinuxos-1.0.0/SHA256SUMS">SHA256SUMS</a></p>
<p style="font-size:13px;color:#9db3a8;margin:12px 0 4px">SHA-256</p>
<code>14b1a8f9b411cd4605124af914e9e799972a83530eb1e82d7f6004b4279672ac</code>
</div>

<div class="note">Check the checksum before you write the image: <code>sha256sum -c SHA256SUMS</code> on Linux, <code>certutil -hashfile &lt;file&gt; SHA256</code> on Windows. Compare it with the line above.</div>

<h2>Read more</h2>
<ul>
<li><a href="install.html">How to install</a>: writing the USB, booting, the live session, the installer, first boot.</li>
<li><a href="editions.html">Editions</a>: what each edition is for, and what the home edition will be.</li>
<li><a href="guide.html">Guide</a>: requirements, 32 versus 64, how the system works, and the questions a beginner asks.</li>
<li><a href="changelog.html">Changelog</a>, <a href="qa.html">QA checklist</a>, <a href="versioning.html">Versioning</a>, <a href="roadmap.html">Roadmap</a>.</li>
</ul>
