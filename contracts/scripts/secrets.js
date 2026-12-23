const fs = require("node:fs");
function secret(name) {
  const file = process.env[name + "_FILE"];
  if (file) return fs.readFileSync(file, "utf8").trim();
  const value = process.env[name]?.trim();
  if (value && name.endsWith("PRIVATE_KEY") &&
      /^(production|prod)$/i.test(process.env.ENVIRONMENT || "") &&
      process.env.ALLOW_ENV_WALLET_KEYS !== "true") {
    throw new Error(name + " must be mounted as a file");
  }
  return value;
}
module.exports = { secret };
