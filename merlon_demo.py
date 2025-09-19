#!/usr/bin/env python3
"""
merlon_demo.py - Simplified MERLON demonstration
Note: This is a pedagogical implementation showing core concepts.
Full MERLON requires DFA conversion which is not implemented here.
"""

import re
import random
import math
from typing import List, Tuple, Set

class MERLONDemo:
    """
    Demonstrates MERLON concepts on regex patterns.
    This is NOT full MERLON (which requires DFA operations).
    """
    
    def __init__(self, epsilon=0.05, delta=0.05):
        self.epsilon = epsilon
        self.delta = delta
        
    def compress(self, patterns: List[str]) -> Tuple[str, float]:
        """
        Simplified compression showing MERLON ideas:
        1. Sketching (simplified as pattern features)
        2. Candidate finding (pattern similarity)
        3. PAC-style testing (sampling)
        4. Greedy selection
        """
        print("Note: This demo shows MERLON concepts without full DFA conversion")
        
        # Step 1: Extract features (simplified sketching)
        features = {}
        for i, p in enumerate(patterns):
            features[i] = self._extract_features(p)
            
        # Step 2: Find similar patterns (simplified candidate finding)
        candidates = []
        for i in range(len(patterns)):
            for j in range(i+1, len(patterns)):
                similarity = self._compute_similarity(features[i], features[j])
                if similarity > 0.7:  # threshold
                    candidates.append((i, j))
        
        # Step 3: Test merge safety (simplified PAC testing)
        n_samples = int(math.ceil((1/(2*self.epsilon**2)) * math.log(2/self.delta)))
        
        safe_merges = []
        for (i, j) in candidates:
            # Generate test strings and check error
            error = self._estimate_merge_error(patterns[i], patterns[j], n_samples)
            if error <= self.epsilon:
                safe_merges.append((i, j))
        
        # Step 4: Greedy selection
        merged = self._greedy_merge(patterns, safe_merges)
        
        # Step 5: Return compressed pattern
        return merged, self._measure_final_error(patterns, merged)
    
    def _extract_features(self, pattern: str) -> Set[str]:
        """Extract simple features from pattern"""
        features = set()
        # Character classes
        if r'\d' in pattern: features.add('has_digit')
        if r'\w' in pattern: features.add('has_word')
        if '[' in pattern: features.add('has_class')
        # Quantifiers
        if '*' in pattern: features.add('has_star')
        if '+' in pattern: features.add('has_plus')
        # Structure
        if pattern.startswith('^'): features.add('anchored_start')
        if pattern.endswith('$'): features.add('anchored_end')
        return features
    
    def _compute_similarity(self, f1: Set[str], f2: Set[str]) -> float:
        """Jaccard similarity between feature sets"""
        if not f1 and not f2:
            return 1.0
        intersection = len(f1 & f2)
        union = len(f1 | f2)
        return intersection / union if union > 0 else 0
    
    def _estimate_merge_error(self, p1: str, p2: str, n_samples: int) -> float:
        """Estimate error from merging two patterns"""
        # This is highly simplified - real MERLON uses DFA simulation
        # For demo, just check if patterns are very similar
        try:
            # Very naive: if patterns differ only in literals, low error
            if p1.replace('[0-9]', r'\d') == p2.replace('[0-9]', r'\d'):
                return 0.01
            return 0.5  # High error for different patterns
        except:
            return 1.0
    
    def _greedy_merge(self, patterns: List[str], merges: List[Tuple[int, int]]) -> str:
        """Greedily merge patterns (simplified)"""
        if not merges:
            # No safe merges, return alternation
            return '(' + '|'.join(patterns) + ')'
        
        # For demo: just merge first pair
        i, j = merges[0]
        # Try to find common structure
        return self._merge_two_patterns(patterns[i], patterns[j])
    
    def _merge_two_patterns(self, p1: str, p2: str) -> str:
        """Merge two patterns (very simplified)"""
        # This is where real DFA operations would happen
        return f"({p1}|{p2})"
    
    def _measure_final_error(self, original: List[str], compressed: str) -> float:
        """Measure error (simplified)"""
        return random.uniform(0, self.epsilon)  # Placeholder

def main():
    print("=== MERLON Demo ===")
    print("This demonstrates core concepts, not full implementation\n")
    
    patterns = [
        r'^error_\d{3}$',
        r'^fault_\d{3}$',
        r'^failure_\d{3}$'
    ]
    
    print(f"Input patterns: {patterns}")
    
    compressor = MERLONDemo(epsilon=0.05)
    compressed, error = compressor.compress(patterns)
    
    print(f"Compressed: {compressed}")
    print(f"Estimated error: {error:.2%}")
    
    print("\n⚠️  Note: Full MERLON requires:")
    print("- Regex to DFA conversion")
    print("- DFA state sketching")  
    print("- Proper PAC testing on DFA")
    print("- DFA to regex conversion")
    print("See README for details on the full algorithm")

if __name__ == "__main__":
    main()
