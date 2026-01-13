// File ini tidak digunakan dalam versi terbaru
// Aplikasi menggunakan form submission tradisional ke /hasil
document.addEventListener('DOMContentLoaded', function () {
  // Validasi form input
  const form = document.querySelector('form');
  if (form) {
    form.addEventListener('submit', function (e) {
      const kedatangan = document.getElementById('kedatangan');
      const pelayanan = document.getElementById('pelayanan');
      
      if (!kedatangan.value || !pelayanan.value) {
        e.preventDefault();
        alert('Harap isi semua field input');
        return;
      }
      
      const kedatanganVal = parseFloat(kedatangan.value);
      const pelayananVal = parseFloat(pelayanan.value);
      
      if (kedatanganVal <= 0 || pelayananVal <= 0) {
        e.preventDefault();
        alert('Nilai input harus lebih besar dari 0');
        return;
      }
    });
  }
});
