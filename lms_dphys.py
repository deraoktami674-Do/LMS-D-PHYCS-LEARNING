
<!doctype html>
<html lang="id">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width,initial-scale=1" />
  <title>D`phycs Learning</title>
  <style>
    :root{
      --bg:#e6f7ff; --card:#ffffff; --accent:#3aa0df; --muted:#6b7b88;
      --radius:12px;
    }
    *{box-sizing:border-box}
    body{font-family:Inter,Segoe UI,Roboto,Arial,sans-serif;margin:0;background:linear-gradient(180deg,#eef9ff,#e6f7ff);color:#123}
    header{background:linear-gradient(180deg,#d7f0ff,#eaf9ff);padding:22px 18px;text-align:center;box-shadow:0 2px 10px rgba(0,0,0,.06)}
    header h1{margin:0;font-size:24px}
    header p{margin:6px 0 0;color:var(--muted)}
    .topbar{max-width:1200px;margin:10px auto;padding:0 16px;display:flex;justify-content:space-between;align-items:center;gap:12px}
    .container{display:flex;gap:20px;max-width:1200px;margin:18px auto;padding:0 16px}
    nav{width:260px}
    nav .menu{background:var(--card);padding:14px;border-radius:var(--radius);box-shadow:0 6px 20px rgba(0,0,0,.06)}
    nav button{display:block;width:100%;padding:10px;border:0;background:transparent;text-align:left;border-radius:8px;margin-bottom:6px;cursor:pointer;font-weight:600;color:#034b6b}
    nav button.active{background:linear-gradient(90deg,var(--accent),#66c0ef);color:white}
    main{flex:1}
    .card{background:var(--card);padding:18px;border-radius:var(--radius);box-shadow:0 6px 24px rgba(0,0,0,.06);min-height:320px}
    .field{margin:10px 0}
    label{display:block;margin-bottom:6px;font-weight:700;color:#123}
    input[type=text],input[type=number],textarea,select{width:100%;padding:8px;border-radius:8px;border:1px solid #d6eaf7}
    .row{display:flex;gap:12px}
    .row > *{flex:1}
    .btn{display:inline-block;padding:8px 12px;border-radius:8px;border:0;background:var(--accent);color:white;cursor:pointer}
    .btn.ghost{background:transparent;border:1px solid #cfeefc;color:#123}
    .small{font-size:13px;color:var(--muted)}
    footer{text-align:center;padding:18px;color:var(--muted)}
    @media(max-width:900px){.container{flex-direction:column}nav{width:100%}}
    iframe{border:0;border-radius:10px;background:white;box-shadow:inset 0 1px 0 rgba(255,255,255,.6)}
    .hint{font-size:13px;color:var(--muted);margin-top:8px}
    .meta{display:flex;gap:12px;align-items:center;justify-content:flex-end}
  </style>
</head>
<body>
  <header>
    <h1>D`phycs Learning</h1>
    <p class="small"></p>
    <div class="topbar">
      <div class="small">Teacher: <strong>Dera Oktami</strong></div>
      <div class="meta small">Materi: <strong>suhu dan kalor</strong> ·</div>
    </div>
  </header>

  <div class="container">
<button class="navbtn" data-page="register">🆕 Register</button>
<button class="navbtn" data-page="login">🔐 Login</button>
<section id="login" class="card page" style="display:none">
  <h2>Login</h2>

  <div class="field">
    <label>Username</label>
    <input id="log_user" type="text" placeholder="Username...">
  </div>

  <div class="field">
    <label>Password</label>
    <input id="log_pass" type="password" placeholder="Password...">
  </div>

  <button id="btnLogin" class="btn">Login</button>
  <div id="logMsg" class="small" style="margin-top:8px"></div>
</section>

<script>
// Ambil data akun dari localStorage
function getAccounts(){
    return JSON.parse(localStorage.getItem("accounts_lms")) || [];
}

// Simpan data akun
function saveAccounts(acc){
    localStorage.setItem("accounts_lms", JSON.stringify(acc));
}

// REGISTER
document.getElementById("btnRegister").onclick = () => {
    const nama = reg_nama.value.trim();
    const user = reg_user.value.trim();
    const pass = reg_pass.value.trim();
    const role = reg_role.value;

    if(!nama || !user || !pass || !role){
        regMsg.innerText = "Semua kolom wajib diisi!";
        regMsg.style.color = "red";
        return;
    }

    const acc = getAccounts();

    // cek username sudah dipakai?
    if(acc.some(a=>a.user === user)){
        regMsg.innerText = "Username sudah digunakan!";
        regMsg.style.color = "red";
        return;
    }

    // simpan akun
    acc.push({ nama, user, pass, role });
    saveAccounts(acc);

    regMsg.innerText = "Registrasi berhasil!";
    regMsg.style.color = "green";
};

<!-- REGISTER -->
<section id="register" class="card page" style="display:none">
  <h2>Register</h2>

  <div class="field">
    <label>Nama Lengkap</label>
    <input id="reg_nama" type="text" placeholder="Nama lengkap...">
  </div>

  <div class="field">
    <label>Username</label>
    <input id="reg_user" type="text" placeholder="Username...">
  </div>

  <div class="field">
    <label>Password</label>
    <input id="reg_pass" type="password" placeholder="Password...">
  </div>

  <div class="field">
    <label>Daftar Sebagai</label>
    <select id="reg_role">
      <option value="">-- Pilih Peran --</option>
      <option value="teacher">Guru</option>
      <option value="student">Siswa</option>
    </select>
  </div>

  <button id="btnRegister" class="btn">Daftar</button>

  <div id="regMsg" class="small" style="margin-top:8px"></div>
</section>



// LOGIN
document.getElementById("btnLogin").onclick = () => {
    const user = log_user.value.trim();
    const pass = log_pass.value.trim();

    const acc = getAccounts();

    const found = acc.find(a => a.user===user && a.pass===pass);

    if(found){
        logMsg.innerText = "Login berhasil! Anda masuk sebagai " + found.role;
        logMsg.style.color = "green";

        // simpan sesi login
        localStorage.setItem("current_user", JSON.stringify(found));

    } else {
        logMsg.innerText = "Username atau password salah!";
        logMsg.style.color = "red";
    }
};
</script>

<section id="register" class="card page" style="display:none">
  <h2>Register</h2>

  <div class="field">
    <label>Nama</label>
    <input id="reg_nama" type="text" placeholder="Nama lengkap...">
  </div>

  <div class="field">
    <label>Username</label>
    <input id="reg_user" type="text" placeholder="Username...">
  </div>

  <div class="field">
    <label>Password</label>
    <input id="reg_pass" type="password" placeholder="Password...">
  </div>

  <div class="field">
    <label>Daftar sebagai</label>
    <select id="reg_role">
      <option value="">-- Pilih --</option>
      <option value="teacher">Teacher</option>
      <option value="student">Student</option>
    </select>
  </div>

  <button id="btnRegister" class="btn">Register</button>
  <div id="regMsg" class="small" style="margin-top:8px"></div>
</section>


<!-- ================= MENU UTAMA ================= -->
<nav id="mainNav" style="display:none;">
  <div class="menu card">

    <button class="navbtn active" data-page="home">🏠 Home</button>
    <button class="navbtn active" data-page="absen">🧾 Absen</button>
    <button class="navbtn active" data-page="tujuan">🎯 Tujuan Pembelajaran</button>
    <button class="navbtn active" data-page="video">🎬 Video Apersepsi</button>
    <button class="navbtn active" data-page="pemantik">❓ Pertanyaan Pemantik</button>
    <button class="navbtn active" data-page="ringkasan">📖 Suhu dan Kalor</button>
    <button class="navbtn active" data-page="pretest">📝 Pre-Test</button>
    <button class="navbtn active" data-page="flipbook">📚 Flipbook (Bahan Ajar)</button>
    <button class="navbtn active" data-page="lkpd">🧩 LKPD</button>
    <button class="navbtn active" data-page="phet">🔬 PhET</button>
    <button class="navbtn active" data-page="posttest">✅ Post-Test</button>
    <button class="navbtn active" data-page="refleksi">💭 Refleksi</button>

    <!-- Discussion -->
    <button class="navbtn" data-page="discussion">👩‍💻 Discussion</button>

    <hr>

    <button id="exportCsv" class="btn">⬇️ Ekspor Data (CSV)</button>
    <button id="clearStorage" class="btn ghost">🧹 Hapus Data Lokal</button>

  </div>
</nav>

    <main>
      <!-- HOME -->
      <section id="home" class="card page">
        <h2> Selamat datang di D`phycs Learning</h2>
        <p>“Halo adik-adik! Selamat datang di kelas Fisika Suhu dan Kalor.
Di kelas ini kalian akan belajar tentang suhu, berbagai skala pengukurannya, serta bagaimana kalor berpindah dalam kehidupan sehari-hari. Silakan gunakan menu di samping untuk membuka Pembelajaran kita pada hariini,yuk mulai belajar dengan rasa ingin tahu👋✨.”</p>
             </section>

     
     <section id="absen" class="card page" style="display:none">
  <h2>Absen</h2>
  <div class="field">
    <label>Nama</label>
    <input id="abs_nama" type="text" placeholder="Nama lengkap...">
  </div>
  <div class="field">
    <label>Keterangan</label>
    <select id="abs_ket">
      <option>Hadir</option>
      <option>Izin</option>
      <option>Sakit</option>
    </select>
  </div>
  <div class="field row">
    <button id="kirimAbsen" class="btn">Kirim Absen</button>
    <button id="resetAbsen" class="btn ghost">Reset</button>
  </div>
  <div id="absMsg" class="small" style="margin-top:8px"></div>
</section>

<script>
  // Ambil elemen
  const absNama = document.getElementById("abs_nama");
  const absKet = document.getElementById("abs_ket");
  const absMsg = document.getElementById("absMsg");
  const kirimBtn = document.getElementById("kirimAbsen");
  const resetBtn = document.getElementById("resetAbsen");

  // Fungsi kirim absen
  kirimBtn.addEventListener("click", () => {
    const nama = absNama.value.trim();
    const ket = absKet.value;

    if (nama === "") {
      absMsg.textContent = "Silakan isi nama Anda terlebih dahulu.";
      absMsg.style.color = "red";
      return;
    }

    // Ambil data absen dari localStorage
    let dataAbsen = JSON.parse(localStorage.getItem("dataAbsen")) || [];

    // Tambahkan absen baru
    dataAbsen.push({ nama, keterangan: ket, waktu: new Date().toLocaleString() });

    // Simpan kembali ke localStorage
    localStorage.setItem("dataAbsen", JSON.stringify(dataAbsen));

    absMsg.textContent = `Absen berhasil dikirim!`;
    absMsg.style.color = "green";

    // Reset form
    absNama.value = "";
    absKet.selectedIndex = 0;
  });

  // Fungsi reset absen
  resetBtn.addEventListener("click", () => {
    absNama.value = "";
    absKet.selectedIndex = 0;
    absMsg.textContent = "";
  });
</script>


     <!-- TUJUAN PEMBELAJARAN -->
<section id="tujuan" class="card page" style="display:none">
  <h2>Tujuan Pembelajaran</h2>
  <div contenteditable="true" id="tujuanContent" style="min-height:140px;border:1px dashed #e3f4fb;padding:12px;border-radius:8px">
    <ol>
      <li>Peserta didik mampu menerapkan konsep perpindahan kalor (konduksi, konveksi, dan radiasi) dalam mengidentifikasi peristiwa yang sesuai di kehidupan sehari-hari</li>
      <li>Peserta didik mampu menganalisis perbedaan antara suhu dan kalor serta kaitannya dengan perubahan wujud zat</li>
      <li>Peserta didik mampu mengevaluasi keterkaitan antara massa, kalor jenis, dan perubahan suhu dalam situasi perhitungan</li>
    </ol>
  </div>
  <div style="margin-top:10px">
    <button id="saveTujuan" class="btn">Simpan Tujuan</button>
    <span id="tujuanSaved" class="small" style="margin-left:10px;display:none;color:green">Tersimpan</span>
  </div>
</section>

<script>
  // Tombol simpan Tujuan Pembelajaran
  const saveBtn = document.getElementById("saveTujuan");
  const tujuanSaved = document.getElementById("tujuanSaved");
  const tujuanContent = document.getElementById("tujuanContent");

  saveBtn.addEventListener("click", () => {
    // Ambil konten HTML (termasuk <ol> dan <li>)
    const content = tujuanContent.innerHTML;

    // Simpan ke localStorage
    localStorage.setItem("tujuanPembelajaran", content);

    // Tampilkan pesan tersimpan sebentar
    tujuanSaved.style.display = "inline";
    setTimeout(() => { tujuanSaved.style.display = "none"; }, 2000);
  });

  // Ambil data tersimpan saat halaman di-load
  window.addEventListener("load", () => {
    const savedContent = localStorage.getItem("tujuanPembelajaran");
    if(savedContent) {
      tujuanContent.innerHTML = savedContent;
    }
  });
</script>

<!-- VIDEO APERSEPSI -->
<section id="video" class="card page" style="display:block; max-width:800px; margin:auto;">
  <h2 style="text-align:center;">🎬 Video Apersepsi</h2>
  <div style="position:relative; padding-bottom:56.25%; height:0; overflow:hidden; border:1px solid #ccc; border-radius:8px; margin-top:12px;">
    <iframe 
      src="https://www.youtube.com/embed/UdNiautcNFQ?si=dkAB3xL7HPZYsXjL" 
      style="position:absolute; top:0; left:0; width:100%; height:100%;" 
      frameborder="0" 
      allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" 
      allowfullscreen 
      title="Video Apersepsi">
    </iframe>
  </div>
  <p style="text-align:center; margin-top:8px;">
    Silakan tonton video apersepsi berikut sebagai pengantar sebelum mempelajari materi.
  </p>
</section>

<!-- PERTANYAAN PEMANTIK -->
<section id="pemantik" class="card page" style="display:none">
  <h2>Pertanyaan Pemantik</h2>

  <!-- Pertanyaan tidak bisa diedit oleh siswa -->
  <div style="padding:10px; background:#f0faff; border-radius:8px; margin-bottom:12px;">
    <p><b>1.</b> Mengapa saat kalian menyentuh sendok logam dan sendok plastik di ruangan yang sama, sendok terasa lebih dingin?</p>
    <p><b>2.</b> Mengapa jika air panas dicampur air dingin, suhunya menjadi hangat?</p>
  </div>

  <!-- Kolom jawaban siswa -->
  <div 
    id="pemantikJawaban" 
    contenteditable="true" 
    style="min-height:120px; border:1px dashed #9acbe8; padding:12px; border-radius:8px; background:#ffffff;"
    placeholder="Ketik jawabanmu di sini...">
  </div>

  <div style="margin-top:10px">
    <button id="savePemantik" class="btn">Simpan Jawaban</button>
    <span id="pemantikSaved" class="small" style="margin-left:10px; display:none; color:green">
      ✓ Tersimpan
    </span>
  </div>
</section>

<script>
  const savePemantikBtn = document.getElementById("savePemantik");
  const pemantikSaved = document.getElementById("pemantikSaved");
  const pemantikJawaban = document.getElementById("pemantikJawaban");

  // Simpan jawaban
  savePemantikBtn.addEventListener("click", () => {
    const jawaban = pemantikJawaban.innerText.trim();

    if(jawaban === "") {
      alert("Silakan isi jawaban pertanyaan pemantik terlebih dahulu.");
      return;
    }

    let semuaJawaban = JSON.parse(localStorage.getItem("jawabanSiswa")) || {};
    semuaJawaban["pertanyaanPemantik"] = jawaban;

    localStorage.setItem("jawabanSiswa", JSON.stringify(semuaJawaban));

    pemantikSaved.style.display = "inline";
    setTimeout(() => { pemantikSaved.style.display = "none"; }, 2000);
  });

  // Tampilkan jawaban lama jika ada
  window.addEventListener("load", () => {
    const semuaJawaban = JSON.parse(localStorage.getItem("jawabanSiswa"));
    if (semuaJawaban && semuaJawaban["pertanyaanPemantik"]) {
      pemantikJawaban.innerText = semuaJawaban["pertanyaanPemantik"];
    }
  });
</script>


<!-- Suhu dan kalor -->
<section id="ringkasan" class="card page" style="display:none">

  <h2>suhu dan kalor 👩‍💻</h2>

  <div id="ringkasanContent" contenteditable="true" 
       style="min-height:120px;border:1px dashed #e3f4fb;padding:12px;border-radius:8px">

    <h3 style="color:#006699;">📘 Suhu</h3>
    <p><b>Suhu</b> adalah ukuran panas atau dinginnya suatu benda. Semakin cepat gerak partikel, semakin tinggi suhunya.</p>

    <ul>
      <li>Celsius (°C)</li>
      <li>Reamur (°R)</li>
      <li>Fahrenheit (°F)</li>
      <li>Kelvin (K)</li>
    </ul>

    <h3 style="color:#006699;">🔥 Kalor</h3>
    <p><b>Kalor</b> adalah energi panas yang berpindah dari benda bersuhu tinggi ke benda bersuhu rendah.</p>

    <ul>
      <li>Massa benda</li>
      <li>Kenaikan suhu (ΔT)</li>
      <li>Panas jenis zat (c)</li>
    </ul>


    <h3 style="color:#006699;">⚡ Perpindahan Kalor</h3>
    <ul>
      <li>Konduksi – melalui zat padat tanpa perpindahan partikel.</li>
      <li>Konveksi – disertai perpindahan partikel (cair/gas).</li>
      <li>Radiasi – tanpa medium.</li>
    </ul>


    <h3 style="color:#006699;">📍 Contoh Penerapan</h3>
    <ul>
      <li>Termometer</li>
      <li>Setrika (konduksi)</li>
      <li>AC & kipas (konveksi)</li>
      <li>Microwave (radiasi)</li>
    </ul>

  </div>

  <div style="margin-top:10px">
    <button id="saveRingkasan" class="btn">Simpan Ringkasan</button>
    <span id="ringkasanSaved" class="small" 
          style="margin-left:10px;display:none;color:green">Tersimpan</span>
  </div>

</section>

      <!-- PRE-TEST -->
<section id="pretest" class="card page" style="display:none">
  <h2>Pre-Test</h2>

  <div class="field">
    <label>Nama</label>
    <input id="pre_nama" type="text" placeholder="Nama siswa...">
  </div>

  <!-- SOAL 1 -->
  <div class="field">
    <label>1) Satuan suhu dalam SI adalah…</label>
    <select id="pre_q1">
      <option value="">-- Pilih --</option>
      <option value="A">A. Kelvin</option>
      <option value="B">B. Celcius</option>
      <option value="C">C. Reamur</option>
      <option value="D">D. Fahrenheit</option>
      <option value="E">E. Joule</option>
    </select>
  </div>

  <!-- SOAL 2 -->
  <div class="field">
    <label>2) Kalor berpindah dari…</label>
    <select id="pre_q2">
      <option value="">-- Pilih --</option>
      <option value="A">A. Suhu rendah ke tinggi</option>
      <option value="B">B. Suhu tinggi ke rendah</option>
      <option value="C">C. Sama saja</option>
      <option value="D">D. Tidak bisa diprediksi</option>
      <option value="E">E. Semua benar</option>
    </select>
  </div>

  <!-- SOAL 3 -->
  <div class="field">
    <label>3) Alat untuk mengukur suhu adalah…</label>
    <select id="pre_q3">
      <option value="">-- Pilih --</option>
      <option value="A">A. Barometer</option>
      <option value="B">B. Termometer</option>
      <option value="C">C. Higrometer</option>
      <option value="D">D. Anemometer</option>
      <option value="E">E. Kalorimeter</option>
    </select>
  </div>

  <!-- SOAL 4 -->
  <div class="field">
    <label>4) Perpindahan panas tanpa medium adalah…</label>
    <select id="pre_q4">
      <option value="">-- Pilih --</option>
      <option value="A">A. Konduksi</option>
      <option value="B">B. Konveksi</option>
      <option value="C">C. Radiasi</option>
      <option value="D">D. Sublimasi</option>
      <option value="E">E. Difusi</option>
    </select>
  </div>

  <!-- SOAL 5 -->
  <div class="field">
    <label>5) Rumus kalor Q = m.c.ΔT. Huruf c adalah…</label>
    <select id="pre_q5">
      <option value="">-- Pilih --</option>
      <option value="A">A. Massa</option>
      <option value="B">B. Kalor jenis</option>
      <option value="C">C. Perubahan suhu</option>
      <option value="D">D. Kalor total</option>
      <option value="E">E. Energi potensial</option>
    </select>
  </div>

  <div class="field row">
    <button id="kirimPre" class="btn">Kirim Pre-Test</button>
    <button id="resetPre" class="btn ghost">Reset</button>
  </div>

  <div id="preMsg" class="small" style="margin-top:8px"></div>
</section>

<script>
  const btnPre = document.getElementById("kirimPre");
  const resetPre = document.getElementById("resetPre");
  const preMsg = document.getElementById("preMsg");

  btnPre.addEventListener("click", () => {
    const nama = document.getElementById("pre_nama").value.trim();
    const q1 = document.getElementById("pre_q1").value;
    const q2 = document.getElementById("pre_q2").value;
    const q3 = document.getElementById("pre_q3").value;
    const q4 = document.getElementById("pre_q4").value;
    const q5 = document.getElementById("pre_q5").value;

    if (!nama || !q1 || !q2 || !q3 || !q4 || !q5) {
      preMsg.style.color = "red";
      preMsg.innerText = "❗ Lengkapi semua jawaban.";
      return;
    }

    let data = JSON.parse(localStorage.getItem("jawabanPretest")) || {};
    data[nama] = { q1, q2, q3, q4, q5 };
    localStorage.setItem("jawabanPretest", JSON.stringify(data));

    preMsg.style.color = "green";
    preMsg.innerText = "✔ Pre-Test berhasil dikirim.";
  });

  resetPre.addEventListener("click", () => {
    document.getElementById("pre_nama").value = "";
    document.getElementById("pre_q1").value = "";
    document.getElementById("pre_q2").value = "";
    document.getElementById("pre_q3").value = "";
    document.getElementById("pre_q4").value = "";
    document.getElementById("pre_q5").value = "";
    preMsg.innerText = "";
  });
</script>


     <!-- Materi ajar -->
<section id="flipbook" class="card page" style="display:none">
  <h2>Flipbook — Bahan Ajar</h2>
  <p class="small">Masukkan link flipbook (FlipHTML5, Issuu, Heyzine, dll) atau unggah PDF (opsional).</p>

  <div class="field">
    <label>Link Flipbook</label>
    <input id="flip_link" type="text" placeholder="https://..." value="https://heyzine.com/flip-book/e3bf193b6f.html">
  </div>

  <div class="field">
    <label>Atau upload file PDF</label>
    <input id="flip_pdf" type="file" accept="application/pdf">
  </div>

  <div style="margin-top:8px">
    <button id="showFlip" class="btn">Tampilkan Flipbook / PDF</button>
    <button id="clearFlip" class="btn ghost">Hapus</button>
  </div>

  <div id="flipArea" style="margin-top:15px;"></div>
</section>

<script>
document.getElementById("showFlip").addEventListener("click", function () {

  const link = document.getElementById("flip_link").value.trim();
  const file = document.getElementById("flip_pdf").files[0];
  const flipArea = document.getElementById("flipArea");

  flipArea.innerHTML = ""; // bersihkan dulu

  // Jika ada file PDF
  if (file) {
    const url = URL.createObjectURL(file);
    flipArea.innerHTML = `
      <embed src="${url}" type="application/pdf" width="100%" height="500px" style="border-radius:10px;" />
    `;
    return;
  }

  // Jika pakai link flipbook Heyzine
  if (link !== "") {
    flipArea.innerHTML = `
      <iframe src="${link}" 
        width="100%" height="500px" 
        style="border:none; border-radius:10px;">
      </iframe>
    `;
    return;
  }

  alert("Masukkan link flipbook atau upload PDF terlebih dahulu.");
});

document.getElementById("clearFlip").addEventListener("click", function () {
  document.getElementById("flip_link").value = "";
  document.getElementById("flip_pdf").value = "";
  document.getElementById("flipArea").innerHTML = "";
});
</script>

    <!-- LKPD Upload Langsung -->
<section id="lkpd" class="card page" style="display:none">
  <h2>LKPD – Upload PDF</h2>

  <p class="small">Upload file PDF LKPD Anda, dan akan tampil langsung di halaman ini.</p>

  <!-- Upload PDF -->
  <input id="lkpdUpload" type="file" accept="application/pdf" style="margin-top:10px">

  <div style="margin-top:12px">
    <button id="showLkpdPdf" class="btn">Tampilkan LKPD</button>
    <button id="clearLkpdPdf" class="btn ghost">Hapus</button>
  </div>

  <div id="lkpdPdfArea" style="margin-top:15px"></div>
</section>

<script>
  const lkpdUpload = document.getElementById("lkpdUpload");
  const showLkpdPdf = document.getElementById("showLkpdPdf");
  const clearLkpdPdf = document.getElementById("clearLkpdPdf");
  const lkpdPdfArea = document.getElementById("lkpdPdfArea");

  showLkpdPdf.addEventListener("click", () => {
    const file = lkpdUpload.files[0];
    if (!file) {
      alert("Silakan upload file PDF LKPD terlebih dahulu!");
      return;
    }

    const url = URL.createObjectURL(file);

    lkpdPdfArea.innerHTML = `
      <iframe 
        src="${url}" 
        style="width:100%; height:600px; border:1px solid #ccc; border-radius:8px;">
      </iframe>
    `;
  });

  clearLkpdPdf.addEventListener("click", () => {
    lkpdPdfArea.innerHTML = "";
  });
</script>


     <!-- PHET -->
<section id="phet" class="card page" style="display:none">
  <h2>Simulasi PhET</h2>

  <div class="field">
    <label>Masukkan URL PhET (embed URL)</label>
    <input id="phet_link" type="text"
      value="https://phet.colorado.edu/sims/html/energy-forms-and-changes/latest/energy-forms-and-changes_en.html">
  </div>

  <div style="margin-top:8px">
    <button id="showPhet" class="btn">Tampilkan PhET</button>
    <button id="clearPhet" class="btn ghost">Hapus</button>
  </div>

  <div id="phetArea" style="margin-top:12px"></div>
</section>

<script>
  const showPhet = document.getElementById("showPhet");
  const clearPhet = document.getElementById("clearPhet");
  const phetLink = document.getElementById("phet_link");
  const phetArea = document.getElementById("phetArea");

  showPhet.addEventListener("click", () => {
    const url = phetLink.value.trim();
    if (!url) {
      alert("Silakan masukkan link embed PhET!");
      return;
    }

    phetArea.innerHTML = `
      <iframe 
        src="${url}"
        width="100%" 
        height="600px"
        style="border:1px solid #ccc; border-radius:8px;"
        allowfullscreen>
      </iframe>
    `;
  });

  clearPhet.addEventListener("click", () => {
    phetArea.innerHTML = "";
  });
</script>


    <!-- POST-TEST -->
<section id="posttest" class="card page" style="display:none">
  <h2>Post-Test</h2>

  <div class="field">
    <label>Nama</label>
    <input id="post_nama" type="text" placeholder="Nama siswa...">
  </div>

  <!-- SOAL 1 -->
  <div class="field">
    <label>1) Besaran yang memengaruhi besar kecilnya kalor adalah...</label>
    <select id="post_q1">
      <option value="">-- Pilih --</option>
      <option value="A">A. Massa benda, kalor jenis, dan perubahan suhu</option>
      <option value="B">B. Massa, tekanan, dan waktu</option>
      <option value="C">C. Luas permukaan, massa, dan volume</option>
      <option value="D">D. Tekanan, kerapatan, dan luas</option>
      <option value="E">E. Kalor jenis, volume, dan percepatan</option>
    </select>
  </div>

  <!-- SOAL 2 -->
  <div class="field">
    <label>2) Kalor jenis suatu benda menunjukkan...</label>
    <select id="post_q2">
      <option value="">-- Pilih --</option>
      <option value="A">A. Banyak kalor yang dibutuhkan untuk menaikkan suhu 1 kg benda sebesar 1°C</option>
      <option value="B">B. Banyak kalor yang dilepas benda saat berubah fase</option>
      <option value="C">C. Kecepatan benda menyerap kalor</option>
      <option value="D">D. Panas yang dipancarkan benda tiap detik</option>
      <option value="E">E. Perubahan energi mekanik benda</option>
    </select>
  </div>

  <!-- SOAL 3 -->
  <div class="field">
    <label>3) Saat air panas dicampur dengan air dingin, suhu akhir campuran...</label>
    <select id="post_q3">
      <option value="">-- Pilih --</option>
      <option value="A">A. Selalu sama dengan suhu air panas</option>
      <option value="B">B. Selalu sama dengan suhu air dingin</option>
      <option value="C">C. Bergantung pada perbandingan massa dan kalor jenis kedua air</option>
      <option value="D">D. Tidak berubah meskipun dicampur</option>
      <option value="E">E. Bergantung pada tekanan udara</option>
    </select>
  </div>

  <!-- SOAL 4 -->
  <div class="field">
    <label>4) Kalor berpindah dari benda bersuhu tinggi ke benda bersuhu rendah hingga...</label>
    <select id="post_q4">
      <option value="">-- Pilih --</option>
      <option value="A">A. Suhu awal kedua benda sama</option>
      <option value="B">B. Kalor yang hilang lebih besar dari kalor yang diterima</option>
      <option value="C">C. Kedua benda mencapai suhu akhir yang sama (setimbang)</option>
      <option value="D">D. Benda bersuhu lebih tinggi berhenti memancarkan kalor</option>
      <option value="E">E. Massa kedua benda berubah</option>
    </select>
  </div>

  <!-- SOAL 5 -->
  <div class="field">
    <label>5) Rumus asas Black diperoleh dari prinsip...</label>
    <select id="post_q5">
      <option value="">-- Pilih --</option>
      <option value="A">A. Kalor yang diterima = kalor yang dilepas</option>
      <option value="B">B. Tekanan berbanding lurus dengan suhu</option>
      <option value="C">C. Gaya berbanding lurus percepatan</option>
      <option value="D">D. Energi tidak dapat diubah bentuknya</option>
      <option value="E">E. Suhu berubah sebanding massa</option>
    </select>
  </div>

  <!-- TOMBOL -->
  <div class="field row">
    <button id="kirimPost" class="btn">Kirim Post-Test</button>
    <button id="resetPost" class="btn ghost">Reset</button>
  </div>

  <div id="postMsg" class="small" style="margin-top:8px"></div>
</section>

<!-- SCRIPT POST TEST -->
<script>
document.getElementById("kirimPost").onclick = function () {
  let nama = document.getElementById("post_nama").value;
  let q1 = document.getElementById("post_q1").value;
  let q2 = document.getElementById("post_q2").value;
  let q3 = document.getElementById("post_q3").value;
  let q4 = document.getElementById("post_q4").value;
  let q5 = document.getElementById("post_q5").value;

  if (!nama || !q1 || !q2 || !q3 || !q4 || !q5) {
    document.getElementById("postMsg").innerHTML = "❗ Semua soal harus diisi.";
    document.getElementById("postMsg").style.color = "red";
    return;
  }

  document.getElementById("postMsg").innerHTML =
    "✔ Jawaban sudah dikirim. Terima kasih!";
  document.getElementById("postMsg").style.color = "green";
};

document.getElementById("resetPost").onclick = function () {
  document.getElementById("post_nama").value = "";
  document.getElementById("post_q1").value = "";
  document.getElementById("post_q2").value = "";
  document.getElementById("post_q3").value = "";
  document.getElementById("post_q4").value = "";
  document.getElementById("post_q5").value = "";
  document.getElementById("postMsg").innerHTML = "";
};
</script>


    <!-- REFLEKSI -->
<section id="refleksi" class="card page" style="display:none">
  <h2>Refleksi</h2>

  <!-- PERTANYAAN 1 -->
  <div class="field">
    <label>1) Apa yang kamu dapatkan setelah belajar hari ini?</label>
    <textarea id="ref_q1" rows="4" placeholder="Tulis pemahamanmu di sini..."></textarea>
  </div>

  <!-- PERTANYAAN 2 -->
  <div class="field">
    <label>2) Kesulitan apa yang kamu temui saat mempelajari materi ini?</label>
    <textarea id="ref_q2" rows="4" placeholder="Tulis kesulitanmu di sini..."></textarea>
  </div>

  <!-- TOMBOL -->
  <div class="field row">
    <button id="kirimRef" class="btn">Kirim Refleksi</button>
    <button id="resetRef" class="btn ghost">Reset</button>
  </div>

  <div id="refMsg" class="small" style="margin-top:8px"></div>
</section>

<!-- SCRIPT REFLEKSI -->
<script>
document.getElementById("kirimRef").onclick = function () {
  let r1 = document.getElementById("ref_q1").value.trim();
  let r2 = document.getElementById("ref_q2").value.trim();

  if (!r1 || !r2) {
    document.getElementById("refMsg").innerHTML = "❗ Semua pertanyaan refleksi harus diisi.";
    document.getElementById("refMsg").style.color = "red";
    return;
  }

  document.getElementById("refMsg").innerHTML =
    "✔ Refleksi berhasil dikirim. Terima kasih!";
  document.getElementById("refMsg").style.color = "green";
};

document.getElementById("resetRef").onclick = function () {
  document.getElementById("ref_q1").value = "";
  document.getElementById("ref_q2").value = "";
  document.getElementById("refMsg").innerHTML = "";
};
</script>


   
<script>
// NAVIGATION
document.querySelectorAll('.navbtn').forEach(b=>b.addEventListener('click',e=>{
  document.querySelectorAll('.navbtn').forEach(x=>x.classList.remove('active'));
  e.currentTarget.classList.add('active');
  showPage(e.currentTarget.dataset.page);
}));
function showPage(id){document.querySelectorAll('.page').forEach(p=>p.style.display='none');document.getElementById(id).style.display='block'}

// STORAGE HELPERS
function readStore(){try{return JSON.parse(localStorage.getItem('lms_dop')||'[]')}catch(e){return[]}}
function writeStore(arr){localStorage.setItem('lms_dop',JSON.stringify(arr))}
function pushRecord(type,nama,data){const arr=readStore();arr.push({ts:new Date().toISOString(),type,nama,data});writeStore(arr)}

// Save editable content
function saveHtml(key, id, hintId){
  const v = document.getElementById(id).innerHTML;
  localStorage.setItem(key, v);
  if(hintId) { document.getElementById(hintId).style.display='inline'; setTimeout(()=>document.getElementById(hintId).style.display='none',2000) }
}
window.addEventListener('load',()=>{
  // load saved content
  if(localStorage.getItem('kata_budera')) document.getElementById('kataContent').innerHTML = localStorage.getItem('kata_budera');
  if(localStorage.getItem('tujuan_budera')) document.getElementById('tujuanContent').innerHTML = localStorage.getItem('tujuan_budera');
  if(localStorage.getItem('pemantik_budera')) document.getElementById('pemantikContent').innerHTML = localStorage.getItem('pemantik_budera');
  if(localStorage.getItem('ringkasan_budera')) document.getElementById('ringkasanContent').innerHTML = localStorage.getItem('ringkasan_budera');
})

// KATA
document.getElementById('saveKata').addEventListener('click',()=>saveHtml('kata_budera','kataContent','kataSaved'))
// TUJUAN
document.getElementById('saveTujuan').addEventListener('click',()=>saveHtml('tujuan_budera','tujuanContent','tujuanSaved'))
// PEMANTIK
document.getElementById('savePemantik').addEventListener('click',()=>saveHtml('pemantik_budera','pemantikContent','pemantikSaved'))
// RINGKASAN
document.getElementById('saveRingkasan').addEventListener('click',()=>saveHtml('ringkasan_budera','ringkasanContent','ringkasanSaved'))

// ABSEN
document.getElementById('kirimAbsen').addEventListener('click',()=>{
  const nama=document.getElementById('abs_nama').value.trim(); const ket=document.getElementById('abs_ket').value;
  if(!nama){document.getElementById('absMsg').textContent='Tulis nama dulu ya.';return}
  pushRecord('Absen',nama,{ket}); document.getElementById('absMsg').textContent='Absen terkirim.';
});
document.getElementById('resetAbsen').addEventListener('click',()=>{document.getElementById('abs_nama').value='';document.getElementById('absMsg').textContent=''});

// PRETEST
document.getElementById('kirimPre').addEventListener('click',()=>{
  const nama=document.getElementById('pre_nama').value.trim(); const q1=document.getElementById('pre_q1').value;
  if(!nama||q1.startsWith('--')){document.getElementById('preMsg').textContent='Isi nama dan pilihan dulu ya.';return}
  pushRecord('Pre-Test',nama,{q1}); document.getElementById('preMsg').textContent='Pre-test tersimpan.';
});
document.getElementById('resetPre').addEventListener('click',()=>{document.getElementById('pre_nama').value='';document.getElementById('pre_q1').selectedIndex=0;document.getElementById('preMsg').textContent=''});

// POSTTEST
document.getElementById('kirimPost').addEventListener('click',()=>{
  const nama=document.getElementById('post_nama').value.trim(); const q1=document.getElementById('post_q1').value;
  if(!nama||q1.startsWith('--')){document.getElementById('postMsg').textContent='Isi nama dan pilihan dulu ya.';return}
  pushRecord('Post-Test',nama,{q1}); document.getElementById('postMsg').textContent='Post-test tersimpan.';
});
document.getElementById('resetPost').addEventListener('click',()=>{document.getElementById('post_nama').value='';document.getElementById('post_q1').selectedIndex=0;document.getElementById('postMsg').textContent=''});

// TUGAS
document.getElementById('kirimRef').addEventListener('click',()=>{
  const txt=document.getElementById('ref_text').value.trim();
  if(!txt){document.getElementById('refMsg').textContent='Tulis refleksi dulu.';return}
  pushRecord('Refleksi','-',{ref:txt}); document.getElementById('refMsg').textContent='Refleksi tersimpan.';
});
document.getElementById('resetRef').addEventListener('click',()=>{document.getElementById('ref_text').value='';document.getElementById('refMsg').textContent=''});

// FLIPBOOK/PDF
document.getElementById('showFlip').addEventListener('click',()=>{
  const link=document.getElementById('flip_link').value.trim(); const file=document.getElementById('flip_pdf').files[0];
  const area=document.getElementById('flipArea'); area.innerHTML='';
  if(file){
    const url=URL.createObjectURL(file);
    area.innerHTML = '<iframe src=\"'+url+'\" width=\"100%\" height=\"600\"></iframe>';
  } else if(link){
    // try to use direct link or embed link
    area.innerHTML = '<iframe src=\"'+link+'\" width=\"100%\" height=\"600\"></iframe>';
  } else { area.innerHTML='<div class=\"small\">Pilih file PDF atau masukkan link flipbook.</div>' }
});
document.getElementById('clearFlip').addEventListener('click',()=>{document.getElementById('flip_link').value='';document.getElementById('flip_pdf').value='';document.getElementById('flipArea').innerHTML=''});

// LIVEWORKSHEETS
document.getElementById('showLw').addEventListener('click',()=>{
  const link=document.getElementById('lw_link').value.trim(); const area=document.getElementById('lwArea'); area.innerHTML='';
  if(!link){area.innerHTML='<div class=\"small\">Masukkan link Liveworksheets.</div>';return}
  area.innerHTML = '<iframe src=\"'+link+'\" width=\"100%\" height=\"700\"></iframe>';
});
document.getElementById('clearLw').addEventListener('click',()=>{document.getElementById('lw_link').value='';document.getElementById('lwArea').innerHTML=''});

// PHET
document.getElementById('showPhet').addEventListener('click',()=>{
  const link=document.getElementById('phet_link').value.trim(); const area=document.getElementById('phetArea'); area.innerHTML='';
  if(!link){area.innerHTML='<div class=\"small\">Masukkan link PhET.</div>';return}
  area.innerHTML = '<iframe src=\"'+link+'\" width=\"100%\" height=\"700\"></iframe>';
});
document.getElementById('clearPhet').addEventListener('click',()=>{document.getElementById('phet_link').value='';document.getElementById('phetArea').innerHTML=''});

// YOUTUBE EMBED (handle url or id)
function extractYouTubeId(url){
  if(!url) return '';
  // common patterns
  try{
    const u = url.trim();
    // if just ID
    if(u.length===11 && !u.includes('http')) return u;
    const m = u.match(/(?:v=|\/embed\/|youtu\.be\/)([A-Za-z0-9_-]{11})/);
    return m?m[1]:'';
  }catch(e){return ''}
}
document.getElementById('embedYt').addEventListener('click',()=>{
  const raw=document.getElementById('yt_input').value.trim(); const area=document.getElementById('ytArea');
  const id = extractYouTubeId(raw);
  if(!id){area.innerHTML='<div class=\"small\">Masukkan URL atau ID YouTube yang valid.</div>';return}
  const embed = 'https://www.youtube.com/embed/'+id+'?rel=0';
  area.innerHTML = '<iframe src=\"'+embed+'\" width=\"100%\" height=\"450\" allowfullscreen></iframe>';
});
document.getElementById('clearYt').addEventListener('click',()=>{document.getElementById('yt_input').value='';document.getElementById('ytArea').innerHTML=''});

// EXPORT CSV
function toCSV(rows){if(!rows||!rows.length) return ''; const keys=Object.keys(rows[0]); const esc=v=>('\"'+String(v).replace(/\"/g,'\"\"')+'\"'); const hdr=keys.map(esc).join(','); const body=rows.map(r=>keys.map(k=>esc(r[k])).join(',')).join('\\n'); return hdr+'\\n'+body}
document.getElementById('exportCsv').addEventListener('click',()=>{
  const rows = readStore();
  if(!rows.length){alert('Belum ada data.'); return}
  const flat = rows.map(r=>({ts:r.ts,type:r.type,nama:r.nama,data:JSON.stringify(r.data)}));
  const csv = toCSV(flat); const blob=new Blob([csv],{type:'text/csv'}); const url=URL.createObjectURL(blob); const a=document.createElement('a'); a.href=url; a.download='data_lms_dop.csv'; a.click(); URL.revokeObjectURL(url);
})

// CLEAR STORAGE
document.getElementById('clearStorage').addEventListener('click',()=>{ if(confirm('Hapus semua data lokal (localStorage)?')){ localStorage.removeItem('lms_dop'); alert('Data dihapus.'); } })

// SAVE content helpers for other save buttons are already wired above via saveHtml calls

</script>
<!-- ======================= -->
<!-- 🔹 HALAMAN DISCUSSION   -->
<!-- ======================= -->
<section id="discussion" class="card page" style="display:none">
  <h2>Forum Diskusi</h2>
  <p>Gunakan forum ini untuk bertanya, berdiskusi, atau memberi pendapat.</p>

  <!-- NAMA SISWA -->
  <div class="field">
    <label>Nama Anda</label>
    <input id="chatName" type="text" placeholder="Masukkan nama...">
  </div>

  <!-- KOTAK CHAT -->
  <div id="chatBox" 
       style="height:260px; overflow-y:auto; border:1px solid #ccc; padding:10px; border-radius:8px; background:white; margin-top:10px;">
  </div>

  <!-- INPUT PESAN -->
  <div style="margin-top:10px; display:flex; gap:8px;">
    <input id="chatInput" type="text" placeholder="Tulis pesan..." 
           style="flex:1; padding:10px; border-radius:8px; border:1px solid #bbb;">
    <button onclick="sendChat()" class="btn">Kirim</button>
  </div>

  <div id="chatMsg" class="small" style="margin-top:8px;"></div>
</section>

<script>
function sendChat() {
    const box = document.getElementById("chatBox");
    const input = document.getElementById("chatInput");
    const name = document.getElementById("chatName").value.trim();
    const msgBox = document.getElementById("chatMsg");

    // Validasi nama
    if (name === "") {
        msgBox.textContent = "⚠ Silakan isi nama dulu!";
        msgBox.style.color = "red";
        return;
    }

    // Validasi pesan
    if (input.value.trim() === "") return;

    const msg = document.createElement("div");
    msg.innerHTML = `<strong>${name}:</strong> ${input.value}`;
    msg.style.margin = "8px 0";

    box.appendChild(msg);
    input.value = "";
    msgBox.textContent = "";
    box.scrollTop = box.scrollHeight;
}
</script>
</script>

<!-- SCRIPT LOGIN & REGISTER (tempel di sini) -->
<script>
// ... semua kode login register yang saya berikan ...
</script>

</body>
</html>


   <script>
// =============================
// SISTEM HALAMAN
// =============================
function showPage(page){
  document.querySelectorAll(".page").forEach(p => p.style.display = "none");
  const target = document.getElementById(page);
  if(target) target.style.display = "block";
}

// aktifkan tombol di menu
document.querySelectorAll(".navbtn").forEach(btn => {
  btn.addEventListener("click", () => {
    showPage(btn.dataset.page);
  });
});

// =============================
// GET & SAVE ACCOUNT
// =============================
function getAccounts(){
  return JSON.parse(localStorage.getItem("accounts_lms")) || [];
}
function saveAccounts(list){
  localStorage.setItem("accounts_lms", JSON.stringify(list));
}

// =============================
// REGISTER
// =============================
document.getElementById("btnRegister").onclick = () => {
  const nama = reg_nama.value.trim();
  const user = reg_user.value.trim();
  const pass = reg_pass.value.trim();
  const role = reg_role.value;

  if(!nama || !user || !pass || !role){
    regMsg.textContent = "Semua kolom wajib diisi!";
    regMsg.style.color = "red";
    return;
  }

  const accounts = getAccounts();

  if(accounts.some(a => a.user === user)){
    regMsg.textContent = "Username sudah digunakan!";
    regMsg.style.color = "red";
    return;
  }

  accounts.push({nama, user, pass, role});
  saveAccounts(accounts);

  regMsg.textContent = "Registrasi berhasil!";
  regMsg.style.color = "green";

  showPage("login");
};

// =============================
// LOGIN
// =============================
document.getElementById("btnLogin").onclick = () => {
  const user = log_user.value.trim();
  const pass = log_pass.value.trim();

  const accounts = getAccounts();
  const found = accounts.find(a => a.user === user && a.pass === pass);

  if(found){
    logMsg.textContent = "Login berhasil!";
    logMsg.style.color = "green";

    localStorage.setItem("current_user", JSON.stringify(found));
    showPage("home");

  } else {
    logMsg.textContent = "Username atau password salah!";
    logMsg.style.color = "red";
  }
};
</script>

<script>
document.addEventListener("DOMContentLoaded", () => {
  const user = JSON.parse(localStorage.getItem("current_user"));
  
  if(user){
    document.getElementById("mainNav").style.display = "block";
    showPage("home");
  } else {
    document.getElementById("mainNav").style.display = "none";
    showPage("login");
  }
});
</script>


</body>
</html>

