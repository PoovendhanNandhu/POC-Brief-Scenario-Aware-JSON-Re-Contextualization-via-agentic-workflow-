"""Test script for parallel transformation."""
import json
import sys
from src.graph.workflow import create_workflow

def test_parallel_transformation():
    """Test the parallel transformation with sample input."""
    
    # Load sample input
    with open("sample_input.json", "r", encoding="utf-8") as f:
        input_json = json.load(f)
    
    # Create workflow
    workflow = create_workflow()
    
    # Prepare initial state
    initial_state = {
        "input_json": input_json,
        "selected_scenario": 6,  # BlueHaven Hotels scenario
        "node_logs": [],
        "validation_errors": []
    }
    
    print("Starting parallel transformation test...")
    print(f"Transforming to scenario index: 6")
    print("=" * 80)
    
    # Execute workflow
    result = workflow.invoke(initial_state)
    
    # Print results
    print("\n" + "=" * 80)
    print("TRANSFORMATION RESULTS")
    print("=" * 80)
    
    print(f"\nFinal Status: {result.get('final_status', 'UNKNOWN')}")
    print(f"Runtime: {result.get('runtime_ms', 0) / 1000:.2f} seconds")
    
    if "openai_stats" in result:
        stats = result["openai_stats"]
        print(f"\nOpenAI Stats:")
        print(f"  - Total Tokens: {stats.get('total_tokens', 0)}")
        print(f"  - Total API Calls: {stats.get('total_calls', 0)}")
        print(f"  - Model: {stats.get('model', 'unknown')}")
    
    print(f"\nConsistency Score: {result.get('consistency_score', 0):.2f}")
    
    # Show node logs
    print("\nNode Execution Log:")
    for log in result.get("node_logs", []):
        status_icon = "✅" if log.get("status") == "success" else "❌"
        print(f"  {status_icon} {log.get('node', 'Unknown')}: {log.get('duration_ms', 0)}ms")
        if log.get("status") == "failed":
            print(f"     Error: {log.get('error', 'Unknown error')}")
    
    # Show validation errors
    if result.get("validation_errors"):
        print("\nValidation Errors:")
        for error in result["validation_errors"]:
            print(f"  - {error}")
    
    # Save output
    if "transformed_json" in result:
        output_file = "test_parallel_output.json"
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(result["transformed_json"], f, indent=2, ensure_ascii=False)
        print(f"\nTransformed JSON saved to: {output_file}")
    
    print("\n" + "=" * 80)
    
    return result

if __name__ == "__main__":
    try:
        result = test_parallel_transformation()
        sys.exit(0 if result.get("final_status") == "OK" else 1)
    except Exception as e:
        print(f"\n❌ Test failed with error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
