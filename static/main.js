function copyShort() {
  const el = document.getElementById('shortUrl');
  el.select();
  el.setSelectionRange(0, 99999);
  navigator.clipboard.writeText(el.value).then(() => {
    alert('Copied!');
  });
}