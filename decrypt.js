async function decryptMessage(password, encryptedBase64) {
  const enc = new TextEncoder();
  const dec = new TextDecoder();

  // 1. Decode Base64 string into a Uint8Array
  const binaryString = atob(encryptedBase64);
  const payload = Uint8Array.from(binaryString, (c) => c.charCodeAt(0));

  // 2. Extract salt (first 16 bytes), IV (next 12 bytes), and ciphertext + tag
  const salt = payload.slice(0, 16);
  const iv = payload.slice(16, 28);
  const ciphertextWithTag = payload.slice(28);

  // 3. Import the raw password into Web Crypto
  const keyMaterial = await crypto.subtle.importKey(
    "raw",
    enc.encode(password),
    "PBKDF2",
    false,
    ["deriveKey"]
  );

  // 4. Derive the exact same 256-bit AES-GCM key
  const key = await crypto.subtle.deriveKey(
    {
      name: "PBKDF2",
      salt: salt,
      iterations: 600000,
      hash: "SHA-256",
    },
    keyMaterial,
    { name: "AES-GCM", length: 256 },
    false,
    ["decrypt"]
  );

  // 5. Decrypt and verify authenticity
  const decryptedBuffer = await crypto.subtle.decrypt(
    { name: "AES-GCM", iv: iv },
    key,
    ciphertextWithTag
  );

  return dec.decode(decryptedBuffer);
}

// Example usage (paste the output from Python here)
(async () => {
  const password = "correct-horse-battery-staple";
  const encryptedFromPython = "PASTE_BASE64_STRING_HERE";

  try {
    const plaintext = await decryptMessage(password, encryptedFromPython);
    console.log("Decrypted:", plaintext);
  } catch (err) {
    console.error("Decryption failed (wrong password or tampered data).");
  }
})();