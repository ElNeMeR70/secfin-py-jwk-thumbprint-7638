"""secfin-py-jwk-thumbprint-7638 — Computes RFC 7638 canonical JSON Web Key (JWK) SHA-256 thumbprints."""
import json, hashlib, base64
def jwk_thumbprint(jwk):
    keys = {'EC': ('crv','kty','x','y'), 'RSA': ('e','kty','n'), 'oct': ('k','kty')}[jwk['kty']]
    canon = json.dumps({k: jwk[k] for k in keys}, separators=(',', ':'), sort_keys=True).encode('utf-8')
    return base64.urlsafe_b64encode(hashlib.sha256(canon).digest()).decode('ascii').rstrip('=')
