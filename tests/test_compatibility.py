"""
Test suite for compatibility scoring algorithm
Tests pet matching logic and scoring
"""
import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from models import Pet


class TestCompatibilityScoring:
    """Test cases for pet compatibility scoring algorithm"""

    def test_perfect_match(self):
        """Test perfect compatibility (100 score)"""
        pet1 = Pet({
            'S_NO': 1,
            'PET_BEHAVIOUR': 'Friendly',
            'PET_SIZE': 'medium',
            'PET_AGE': 3.0,
            'PET_HEALTH': 'yes'
        })
        pet2 = Pet({
            'S_NO': 2,
            'PET_BEHAVIOUR': 'Friendly',
            'PET_SIZE': 'medium',
            'PET_AGE': 3.0,
            'PET_HEALTH': 'yes'
        })

        score = pet1.calculate_compatibility(pet2)
        assert score == 100

    def test_behavior_both_friendly(self):
        """Test behavior scoring when both pets are friendly"""
        pet1 = Pet({'S_NO': 1, 'PET_BEHAVIOUR': 'Friendly', 'PET_SIZE': 'medium', 'PET_AGE': 3.0, 'PET_HEALTH': 'yes'})
        pet2 = Pet({'S_NO': 2, 'PET_BEHAVIOUR': 'Friendly', 'PET_SIZE': 'medium', 'PET_AGE': 3.0, 'PET_HEALTH': 'yes'})

        score = pet1.calculate_compatibility(pet2)
        assert score == 100  # Should get max behavior points (40)

    def test_behavior_one_friendly(self):
        """Test behavior scoring when one pet is friendly"""
        pet1 = Pet({'S_NO': 1, 'PET_BEHAVIOUR': 'Friendly', 'PET_SIZE': 'medium', 'PET_AGE': 3.0, 'PET_HEALTH': 'yes'})
        pet2 = Pet(
            {'S_NO': 2, 'PET_BEHAVIOUR': 'Not Friendly', 'PET_SIZE': 'medium', 'PET_AGE': 3.0, 'PET_HEALTH': 'yes'})

        score = pet1.calculate_compatibility(pet2)
        assert score == 80  # Should get partial behavior points (20)

    def test_behavior_both_not_friendly(self):
        """Test behavior scoring when neither pet is friendly"""
        pet1 = Pet(
            {'S_NO': 1, 'PET_BEHAVIOUR': 'Not Friendly', 'PET_SIZE': 'medium', 'PET_AGE': 3.0, 'PET_HEALTH': 'yes'})
        pet2 = Pet(
            {'S_NO': 2, 'PET_BEHAVIOUR': 'Not Friendly', 'PET_SIZE': 'medium', 'PET_AGE': 3.0, 'PET_HEALTH': 'yes'})

        score = pet1.calculate_compatibility(pet2)
        assert score == 65  # Should get minimal behavior points (5)

    def test_size_same(self):
        """Test size scoring for same size pets"""
        pet1 = Pet({'S_NO': 1, 'PET_BEHAVIOUR': 'Friendly', 'PET_SIZE': 'medium', 'PET_AGE': 3.0, 'PET_HEALTH': 'yes'})
        pet2 = Pet({'S_NO': 2, 'PET_BEHAVIOUR': 'Friendly', 'PET_SIZE': 'medium', 'PET_AGE': 3.0, 'PET_HEALTH': 'yes'})

        score = pet1.calculate_compatibility(pet2)
        assert score == 100  # Should get max size points (25)

    def test_size_adjacent(self):
        """Test size scoring for adjacent sizes (small-medium or medium-large)"""
        pet1 = Pet({'S_NO': 1, 'PET_BEHAVIOUR': 'Friendly', 'PET_SIZE': 'small', 'PET_AGE': 3.0, 'PET_HEALTH': 'yes'})
        pet2 = Pet({'S_NO': 2, 'PET_BEHAVIOUR': 'Friendly', 'PET_SIZE': 'medium', 'PET_AGE': 3.0, 'PET_HEALTH': 'yes'})

        score = pet1.calculate_compatibility(pet2)
        assert score == 90  # Should get partial size points (15)

    def test_size_opposite(self):
        """Test size scoring for opposite sizes (small-large)"""
        pet1 = Pet({'S_NO': 1, 'PET_BEHAVIOUR': 'Friendly', 'PET_SIZE': 'small', 'PET_AGE': 3.0, 'PET_HEALTH': 'yes'})
        pet2 = Pet({'S_NO': 2, 'PET_BEHAVIOUR': 'Friendly', 'PET_SIZE': 'large', 'PET_AGE': 3.0, 'PET_HEALTH': 'yes'})

        score = pet1.calculate_compatibility(pet2)
        assert score == 80  # Should get minimal size points (5)

    def test_age_same(self):
        """Test age scoring for same age pets"""
        pet1 = Pet({'S_NO': 1, 'PET_BEHAVIOUR': 'Friendly', 'PET_SIZE': 'medium', 'PET_AGE': 3.0, 'PET_HEALTH': 'yes'})
        pet2 = Pet({'S_NO': 2, 'PET_BEHAVIOUR': 'Friendly', 'PET_SIZE': 'medium', 'PET_AGE': 3.0, 'PET_HEALTH': 'yes'})

        score = pet1.calculate_compatibility(pet2)
        assert score == 100  # Should get max age points (20)

    def test_age_close(self):
        """Test age scoring for close ages (within 3 years)"""
        pet1 = Pet({'S_NO': 1, 'PET_BEHAVIOUR': 'Friendly', 'PET_SIZE': 'medium', 'PET_AGE': 2.0, 'PET_HEALTH': 'yes'})
        pet2 = Pet({'S_NO': 2, 'PET_BEHAVIOUR': 'Friendly', 'PET_SIZE': 'medium', 'PET_AGE': 4.0, 'PET_HEALTH': 'yes'})

        score = pet1.calculate_compatibility(pet2)
        assert score == 95  # Should get partial age points (15)

    def test_age_moderate_difference(self):
        """Test age scoring for moderate age difference (3-5 years)"""
        pet1 = Pet({'S_NO': 1, 'PET_BEHAVIOUR': 'Friendly', 'PET_SIZE': 'medium', 'PET_AGE': 2.0, 'PET_HEALTH': 'yes'})
        pet2 = Pet({'S_NO': 2, 'PET_BEHAVIOUR': 'Friendly', 'PET_SIZE': 'medium', 'PET_AGE': 6.0, 'PET_HEALTH': 'yes'})

        score = pet1.calculate_compatibility(pet2)
        assert score == 90  # Should get moderate age points (10)

    def test_age_large_difference(self):
        """Test age scoring for large age difference (>5 years)"""
        pet1 = Pet({'S_NO': 1, 'PET_BEHAVIOUR': 'Friendly', 'PET_SIZE': 'medium', 'PET_AGE': 1.0, 'PET_HEALTH': 'yes'})
        pet2 = Pet({'S_NO': 2, 'PET_BEHAVIOUR': 'Friendly', 'PET_SIZE': 'medium', 'PET_AGE': 10.0, 'PET_HEALTH': 'yes'})

        score = pet1.calculate_compatibility(pet2)
        assert score == 85  # Should get minimal age points (5)

    def test_health_both_healthy(self):
        """Test health scoring when both pets are healthy"""
        pet1 = Pet({'S_NO': 1, 'PET_BEHAVIOUR': 'Friendly', 'PET_SIZE': 'medium', 'PET_AGE': 3.0, 'PET_HEALTH': 'yes'})
        pet2 = Pet({'S_NO': 2, 'PET_BEHAVIOUR': 'Friendly', 'PET_SIZE': 'medium', 'PET_AGE': 3.0, 'PET_HEALTH': 'yes'})

        score = pet1.calculate_compatibility(pet2)
        assert score == 100  # Should get max health points (15)

    def test_health_one_healthy(self):
        """Test health scoring when one pet is healthy"""
        pet1 = Pet({'S_NO': 1, 'PET_BEHAVIOUR': 'Friendly', 'PET_SIZE': 'medium', 'PET_AGE': 3.0, 'PET_HEALTH': 'yes'})
        pet2 = Pet({'S_NO': 2, 'PET_BEHAVIOUR': 'Friendly', 'PET_SIZE': 'medium', 'PET_AGE': 3.0, 'PET_HEALTH': 'no'})

        score = pet1.calculate_compatibility(pet2)
        assert score == 93  # Should get partial health points (8)

    def test_health_both_unhealthy(self):
        """Test health scoring when both pets have health issues"""
        pet1 = Pet({'S_NO': 1, 'PET_BEHAVIOUR': 'Friendly', 'PET_SIZE': 'medium', 'PET_AGE': 3.0, 'PET_HEALTH': 'no'})
        pet2 = Pet({'S_NO': 2, 'PET_BEHAVIOUR': 'Friendly', 'PET_SIZE': 'medium', 'PET_AGE': 3.0, 'PET_HEALTH': 'no'})

        score = pet1.calculate_compatibility(pet2)
        assert score == 88  # Should get minimal health points (3)

    def test_score_range(self):
        """Test that compatibility scores are always between 0-100"""
        # Test worst possible match
        pet1 = Pet(
            {'S_NO': 1, 'PET_BEHAVIOUR': 'Not Friendly', 'PET_SIZE': 'small', 'PET_AGE': 1.0, 'PET_HEALTH': 'no'})
        pet2 = Pet(
            {'S_NO': 2, 'PET_BEHAVIOUR': 'Not Friendly', 'PET_SIZE': 'large', 'PET_AGE': 15.0, 'PET_HEALTH': 'no'})

        score = pet1.calculate_compatibility(pet2)
        assert 0 <= score <= 100

    def test_compatibility_symmetry(self):
        """Test that compatibility is symmetric (A->B == B->A)"""
        pet1 = Pet({'S_NO': 1, 'PET_BEHAVIOUR': 'Friendly', 'PET_SIZE': 'small', 'PET_AGE': 2.0, 'PET_HEALTH': 'yes'})
        pet2 = Pet({'S_NO': 2, 'PET_BEHAVIOUR': 'Friendly', 'PET_SIZE': 'large', 'PET_AGE': 8.0, 'PET_HEALTH': 'no'})

        score1 = pet1.calculate_compatibility(pet2)
        score2 = pet2.calculate_compatibility(pet1)

        assert score1 == score2


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
