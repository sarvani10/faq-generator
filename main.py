#!/usr/bin/env python3
"""
FAQ Generation System - Main Entry Point

This script provides a command-line interface for generating FAQs from documents.
Supports multiple document formats including PDF, DOCX, HTML, and TXT files.
"""

import argparse
import sys
import os
from pathlib import Path

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.faq_generator import FAQGenerator


def main():
    parser = argparse.ArgumentParser(
        description="Generate FAQs from documents using NLP techniques"
    )
    
    parser.add_argument(
        'input',
        help='Input file path or directory containing documents'
    )
    
    parser.add_argument(
        '-o', '--output',
        default='generated_faqs.json',
        help='Output file path (default: generated_faqs.json)'
    )
    
    parser.add_argument(
        '-f', '--format',
        choices=['json', 'txt'],
        default='json',
        help='Output format (default: json)'
    )
    
    parser.add_argument(
        '-n', '--num-faqs',
        type=int,
        default=20,
        help='Maximum number of FAQs to generate (default: 20)'
    )
    
    parser.add_argument(
        '--min-quality',
        type=float,
        default=0.5,
        help='Minimum quality score for FAQs (default: 0.5)'
    )
    
    parser.add_argument(
        '--model',
        default='valhalla/t5-small-qg-prepend',
        help='Question generation model (default: valhalla/t5-small-qg-prepend)'
    )
    
    parser.add_argument(
        '--stats',
        action='store_true',
        help='Display summary statistics after generation'
    )
    
    args = parser.parse_args()
    
    # Validate input
    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Error: Input path '{args.input}' does not exist")
        sys.exit(1)
    
    # Configure FAQ generator
    config = {
        'max_faqs': args.num_faqs,
        'min_quality_score': args.min_quality,
        'question_model': args.model
    }
    
    print("Initializing FAQ Generation System...")
    faq_generator = FAQGenerator(config)
    
    try:
        if input_path.is_file():
            # Process single file
            print(f"Processing single file: {input_path}")
            result = faq_generator.generate_faqs(str(input_path))
        else:
            # Process all supported files in directory
            print(f"Processing directory: {input_path}")
            supported_extensions = ['.txt', '.pdf', '.docx', '.html', '.htm']
            file_paths = []
            
            for ext in supported_extensions:
                file_paths.extend(input_path.glob(f'*{ext}'))
                file_paths.extend(input_path.glob(f'*{ext.upper()}'))
            
            if not file_paths:
                print("No supported document files found in the directory")
                sys.exit(1)
            
            print(f"Found {len(file_paths)} supported files")
            result = faq_generator.generate_faqs_from_multiple_docs([str(p) for p in file_paths])
        
        # Save results
        faq_generator.save_faqs(result, args.output, args.format)
        
        # Display statistics if requested
        if args.stats:
            print("\n" + "="*50)
            print("GENERATION STATISTICS")
            print("="*50)
            stats = faq_generator.get_summary_stats(result)
            
            for key, value in stats.items():
                if isinstance(value, float):
                    print(f"{key.replace('_', ' ').title()}: {value:.3f}")
                else:
                    print(f"{key.replace('_', ' ').title()}: {value}")
        
        # Display sample FAQs
        print("\n" + "="*50)
        print("SAMPLE GENERATED FAQs")
        print("="*50)
        
        faqs = result.get('faqs', [])[:5]  # Show first 5 FAQs
        for i, faq in enumerate(faqs, 1):
            print(f"\n{i}. Q: {faq['question']}")
            print(f"   A: {faq['answer'][:100]}{'...' if len(faq['answer']) > 100 else ''}")
            if 'quality_score' in faq:
                print(f"   Quality: {faq['quality_score']:.2f}")
        
        if len(result.get('faqs', [])) > 5:
            print(f"\n... and {len(result.get('faqs', [])) - 5} more FAQs")
            print(f"See {args.output} for complete results")
        
        print(f"\n✅ FAQ generation completed successfully!")
        print(f"📁 Results saved to: {args.output}")
        print(f"📊 Total FAQs generated: {len(result.get('faqs', []))}")
        
    except Exception as e:
        print(f"❌ Error during FAQ generation: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
