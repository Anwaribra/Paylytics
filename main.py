#!/usr/bin/env python3
"""
Paylytics - PayPal Analytics Pipeline
Main entry point for running the complete data pipeline
"""
import argparse
import logging
import os
from datetime import datetime, timedelta

# Import pipeline components
from data_ingestion.fetch_paypal_data import fetch_historical_transactions
from data_ingestion.webhook_listener import start_webhook_listener
from storage.load_to_postgres import load_transactions_to_db
from processing.etl_pandas import process_transactions
from ml_analysis.fraud_detection import detect_fraud

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def parse_arguments():
    """Parse command line arguments"""
    parser = argparse.ArgumentParser(description='PayPal Analytics Pipeline')
    parser.add_argument('--mode', choices=['historical', 'realtime', 'full'], 
                        default='full', help='Pipeline execution mode')
    parser.add_argument('--days', type=int, default=30,
                        help='Number of days of historical data to fetch')
    parser.add_argument('--skip-ml', action='store_true',
                        help='Skip machine learning analysis')
    return parser.parse_args()

def run_pipeline(args):
    """Execute the data pipeline based on arguments"""
    logger.info(f"Starting Paylytics pipeline in {args.mode} mode")
    
    # Historical data processing
    if args.mode in ['historical', 'full']:
        end_date = datetime.now()
        start_date = end_date - timedelta(days=args.days)
        
        logger.info(f"Fetching historical transactions from {start_date} to {end_date}")
        transactions = fetch_historical_transactions(start_date, end_date)
        
        logger.info(f"Processing {len(transactions)} transactions")
        processed_data = process_transactions(transactions)
        
        logger.info("Loading processed data to PostgreSQL")
        load_transactions_to_db(processed_data)
        
        if not args.skip_ml:
            logger.info("Running fraud detection analysis")
            detect_fraud()
    
    # Real-time webhook listener
    if args.mode in ['realtime', 'full']:
        logger.info("Starting PayPal webhook listener")
        start_webhook_listener()
    
    logger.info("Pipeline execution completed")

if __name__ == "__main__":
    args = parse_arguments()
    run_pipeline(args) 