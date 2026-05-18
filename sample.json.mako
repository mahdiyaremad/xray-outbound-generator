{
  "protocol": "vless",
  "settings": {
    "address": "[address]",
    "port": 443,
    "id": "[hash_id]",
    "flow": "",
    "encryption": "none"
  },
  "tag": "[index] | [sni_domain] ([address])",
  "streamSettings": {
    "network": "xhttp",
    "security": "tls",
    "tlsSettings": {
      "serverName": "[sni_domain]",
      "alpn": [
        "h2",
        "http/1.1"
      ],
      "fingerprint": "chrome",
      "echConfigList": "",
      "verifyPeerCertByName": "",
      "pinnedPeerCertSha256": ""
    },
    "xhttpSettings": {
      "path": "[target_path]",
      "host": "[target_domain]",
      "mode": "auto",
      "xPaddingBytes": "10-50",
      "xPaddingObfsMode": true,
      "xPaddingKey": "mahdiyar",
      "xPaddingHeader": "AMahdiyar",
      "scMaxEachPostBytes": "1000000",
      "noGRPCHeader": false,
      "scMinPostsIntervalMs": "30",
      "xmux": {
        "maxConcurrency": "16-32",
        "maxConnections": 0,
        "cMaxReuseTimes": 0,
        "hMaxRequestTimes": "600-900",
        "hMaxReusableSecs": "1800-3000",
        "hKeepAlivePeriod": 0
      }
    }
  }
}