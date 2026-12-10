<h1>Guide</h1>
<p>Requirements, which image to pick, how the system works, and the questions a beginner actually asks.</p>

<h2>Requirements</h2>
<table>
<tr><th>Item</th><th>What we measured</th><th>What we recommend</th></tr>
<tr><td><b>Memory, live session</b></td><td>268 to 279 MiB used in a 714 MiB machine</td><td>512 MiB works, 1 GB is comfortable</td></tr>
<tr><td><b>Memory, installed</b></td><td>235.77 MiB used in a 739 MiB machine</td><td>1 GB</td></tr>
<tr><td><b>Disk</b></td><td>The system uncompressed is 1.73 GB (64-bit) and 1.67 GB (32-bit)</td><td>A 4 GB disk or larger</td></tr>
<tr><td><b>CPU</b></td><td>i686 or newer for 32-bit, x86_64 for 64-bit</td><td>Any processor from the last two decades</td></tr>
</table>
<div class="note">The memory figures are what the system actually used, as printed by fastfetch inside the session, not the size of the machine it was given. All of them were measured in virtual machines; there is no published measurement on a real 512 MiB laptop yet.</div>

<h2>32-bit or 64-bit</h2>
<table>
<tr><th></th><th>32-bit</th><th>64-bit</th></tr>
<tr><td><b>File</b></td><td>antarlinuxos-3.25-x86.iso</td><td>antarlinuxos-3.25-x86_64.iso</td></tr>
<tr><td><b>Size</b></td><td>1.94 GB</td><td>2.13 GB</td></tr>
<tr><td><b>Runs on</b></td><td>Any 32-bit Intel or AMD processor, including very old machines</td><td>64-bit processors only</td></tr>
<tr><td><b>Pick it when</b></td><td>The machine is old and will not take 64-bit, or has less than 1 GB of memory</td><td>Every other case</td></tr>
</table>
<div class="note">If you do not know your machine's architecture, start with 64-bit: a 32-bit machine will not boot it, and then you try the 32-bit image.</div>

<h2>How the system works</h2>
<div class="two">
<div class="card"><h3>Alpine Linux 3.25</h3><p>A complete distribution built on <b>musl</b> instead of glibc, with <b>BusyBox</b> tools instead of full GNU ones. Smaller and lighter, and the base of a large share of the world's containers and servers.</p></div>
<div class="card"><h3>apk, the package manager</h3><p>Every program is one package, installed with <code>apk add name</code> or from the store's Arabic window. The package lists ship inside the image, so installing from the disc needs no internet.</p></div>
<div class="card"><h3>The live session</h3><p>The live system runs from a read-only SquashFS image with a small writable layer in memory, so changes are lost on restart. That is why it boots quickly from a stick.</p></div>
<div class="card"><h3>Why the image is small</h3><p>No systemd and no extra packages: LXQt and Openbox are lighter than the large desktop environments, and packages were chosen one by one. The whole system is 43,006 files on the 32-bit image.</p></div>
</div>

<h2>Frequently asked questions</h2>
<h3>Will it run on my old laptop?</h3>
<p>That is the case it was built for: 32-bit, the light LXQt desktop, and under 280 MiB of memory in the live session. Our figures come from virtual machines, so if your machine has only 512 MiB, boot the live session from the stick and try it before installing.</p>

<h3>Does it need internet?</h3>
<p>No, neither to run nor to install: the packages it needs are on the disc. You need internet to browse, and to install programs that are not in the image.</p>

<h3>Can I install other programs?</h3>
<p>Yes, from the store's Arabic window or with <code>apk add</code>. Programs on the disc install with no internet; others are downloaded from Alpine's repositories.</p>

<h3>Can I try it without installing?</h3>
<p>Yes. Boot from the stick and use the whole system; nothing is written to the disk, and every change is lost on restart.</p>

<h3>Is the system fully Arabic?</h3>
<p>The system language is Arabic, the interfaces are right to left, and the Arabic fonts are installed. A program you install later may not carry a full Arabic translation, and then it appears in English.</p>

<h3>What is the password in the live session?</h3>
<p>The live session is set to log in automatically as <b>antar</b>, with no password. Administrative actions such as installing ask for a password you set yourself during the installation to the disk.</p>

<h3>Why is the 64-bit release labelled latest and the 32-bit one not?</h3>
<p>Because 64-bit is the default choice for most machines. Both images are 1.0.0 and both are current; the label only says which one a default visitor should take.</p>
