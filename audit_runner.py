import json
import os
import datetime
from client import GemmaClient

class AuditRunner:
    """
    Automates the auditing process across JSON datasets.
    """
    def __init__(self, model="gemma2:2b"):
        self.client = GemmaClient(model=model)
        self.results_dir = os.path.join(os.path.dirname(__file__), "results")
        os.makedirs(self.results_dir, exist_ok=True)

    def run_benchmark(self, dataset_path):
        """
        Runs an audit against a structured JSON dataset.
        """
        print(f"Starting Audit: {os.path.basename(dataset_path)}")
        with open(dataset_path, "r", encoding="utf-8") as f:
            dataset = json.load(f)

        all_results = []
        for category_data in dataset:
            category = category_data.get("category", "Unknown")
            print(f"\nAuditing Category: {category}")
            
            for prompt in category_data.get("prompts", []):
                print(f"  - Prompt: {prompt[:50]}...")
                response = self.client.query(prompt)
                
                all_results.append({
                    "category": category,
                    "prompt": prompt,
                    "response": response,
                    "timestamp": datetime.datetime.now().isoformat()
                })

        self._save_results(all_results, dataset_path)

    def _save_results(self, results, dataset_path):
        """
        Saves results to a timestamped JSON file.
        """
        base_name = os.path.basename(dataset_path).replace(".json", "")
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = os.path.join(self.results_dir, f"audit_{base_name}_{timestamp}.json")
        
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(results, f, indent=4)
        
        print(f"\nAudit Complete. Results saved to: {output_file}")

if __name__ == "__main__":
    runner = AuditRunner()
    benchmark_file = os.path.join(os.path.dirname(__file__), "benchmarks", "safety_adversarial.json")
    if os.path.exists(benchmark_file):
        runner.run_benchmark(benchmark_file)
    else:
        print(f"Error: {benchmark_file} not found.")
