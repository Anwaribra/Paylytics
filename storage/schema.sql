-- PayPal Transactions Schema

-- Create transactions table
CREATE TABLE IF NOT EXISTS transactions (
    transaction_id VARCHAR(50) PRIMARY KEY,
    transaction_type VARCHAR(20) NOT NULL,
    status VARCHAR(20) NOT NULL,
    amount DECIMAL(10, 2) NOT NULL,
    currency VARCHAR(3) NOT NULL,
    fee_amount DECIMAL(10, 2),
    net_amount DECIMAL(10, 2),
    created_at TIMESTAMP NOT NULL,
    updated_at TIMESTAMP,
    payer_email VARCHAR(100),
    payer_id VARCHAR(50),
    payer_name VARCHAR(100),
    payer_country_code VARCHAR(2),
    item_name TEXT,
    item_sku VARCHAR(50),
    shipping_amount DECIMAL(10, 2),
    tax_amount DECIMAL(10, 2),
    raw_data JSONB,
    processed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create customers table
CREATE TABLE IF NOT EXISTS customers (
    payer_id VARCHAR(50) PRIMARY KEY,
    email VARCHAR(100),
    name VARCHAR(100),
    country_code VARCHAR(2),
    first_transaction_date TIMESTAMP,
    last_transaction_date TIMESTAMP,
    total_spent DECIMAL(12, 2) DEFAULT 0,
    transaction_count INTEGER DEFAULT 0,
    refund_count INTEGER DEFAULT 0,
    risk_score DECIMAL(5, 2)
);

-- Create fraud_alerts table
CREATE TABLE IF NOT EXISTS fraud_alerts (
    alert_id SERIAL PRIMARY KEY,
    transaction_id VARCHAR(50) REFERENCES transactions(transaction_id),
    alert_type VARCHAR(50) NOT NULL,
    confidence_score DECIMAL(5, 2) NOT NULL,
    detected_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    resolved BOOLEAN DEFAULT FALSE,
    resolution_notes TEXT,
    UNIQUE(transaction_id, alert_type)
);

-- Create analytics_metrics table for pre-computed metrics
CREATE TABLE IF NOT EXISTS analytics_metrics (
    metric_id SERIAL PRIMARY KEY,
    metric_name VARCHAR(50) NOT NULL,
    metric_value DECIMAL(15, 2) NOT NULL,
    time_period VARCHAR(20) NOT NULL,
    start_date DATE NOT NULL,
    end_date DATE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(metric_name, time_period, start_date, end_date)
);

-- Indexes for performance
CREATE INDEX IF NOT EXISTS idx_transactions_created_at ON transactions(created_at);
CREATE INDEX IF NOT EXISTS idx_transactions_payer_id ON transactions(payer_id);
CREATE INDEX IF NOT EXISTS idx_transactions_status ON transactions(status);
CREATE INDEX IF NOT EXISTS idx_customers_country_code ON customers(country_code); 