
  function generateCaptcha(length = 5) {
    const chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789';
    let captcha = '';
    for (let i = 0; i < length; i++) {
      captcha += chars.charAt(Math.floor(Math.random() * chars.length));
    }
    return captcha;
  }

  const captchaText = document.getElementById('captcha-text');
  const refreshBtn = document.getElementById('captcha-refresh');

  function refreshCaptcha() {
    const newCaptcha = generateCaptcha();
    captchaText.textContent = newCaptcha;

    const hiddenInput = document.getElementById('captcha-value');
    if (hiddenInput) {
      hiddenInput.value = newCaptcha;
    } else {
      const input = document.createElement('input');
      input.type = 'hidden';
      input.name = 'captcha_value';
      input.id = 'captcha-value';
      input.value = newCaptcha;
      document.forms[0].appendChild(input);
    }
  }

  refreshBtn.addEventListener('click', refreshCaptcha);
  window.onload = refreshCaptcha;
