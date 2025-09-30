CREATE TABLE IF NOT EXISTS devices (
  id SERIAL PRIMARY KEY,
  user_key VARCHAR(255) NOT NULL,
  device_type VARCHAR(50) NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_devices_user_key ON devices(user_key);
CREATE INDEX IF NOT EXISTS idx_devices_device_type ON devices(device_type);
