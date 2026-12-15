"""
Test suite for the Calculator class.
"""

import pytest
from calculator.calculator import Calculator, InvalidInputException


class TestAddition:
    """Tests for the add method."""

    def test_add_positive_numbers(self):
        """Test adding two positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_numbers(self):
        """Test adding two negative numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = -3
        expected = -8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_and_negative(self):
        """Test adding positive and negative numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = -3
        expected = 2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_and_positive(self):
        """Test adding negative and positive numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = 3
        expected = -2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_with_zero(self):
        """Test adding positive number with zero."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 0
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_zero_with_positive(self):
        """Test adding zero with positive number."""
        # Arrange
        calc = Calculator()
        a = 0
        b = 5
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_floats(self):
        """Test adding floating point numbers."""
        # Arrange
        calc = Calculator()
        a = 2.5
        b = 3.7
        expected = 6.2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == pytest.approx(expected)


class TestSubtraction:
    """Tests for the subtract method."""

    def test_subtract_positive_numbers(self):
        """Test subtracting positive numbers."""
        assert Calculator().subtract(10, 3) == 7


class TestMultiplication:
    """Tests for the multiply method."""

    def test_multiply_positive_numbers(self):
        """Test multiplying positive numbers."""
        assert Calculator().multiply(4, 5) == 20


class TestDivision:
    """Tests for the divide method."""

    def test_divide_positive_numbers(self):
        """Test dividing positive numbers."""
        assert Calculator().divide(10, 2) == 5

    @pytest.mark.parametrize(
        ("dividend", "divisor", "expected"),
        [(5, 2, 2.5), (10, -2, -5), (10, 1, 10)],
    )
    def test_divide_nonzero_values(self, dividend, divisor, expected):
        assert Calculator().divide(dividend, divisor) == expected

    @pytest.mark.parametrize("zero", [0, -0.0])
    def test_divide_by_zero(self, zero):
        with pytest.raises(ValueError, match="^Cannot divide by zero$"):
            Calculator().divide(5, zero)


class TestOperandValidation:
    """Check the input range for both operands of all four operations."""

    @pytest.mark.parametrize("operation", ["add", "subtract", "multiply", "divide"])
    @pytest.mark.parametrize(
        ("left", "right", "invalid"),
        [
            (-1_000_001, 2, -1_000_001),
            (1_000_001, 2, 1_000_001),
            (2, -1_000_001, -1_000_001),
            (2, 1_000_001, 1_000_001),
            (-1_000_000.5, 2, -1_000_000.5),
            (2, 1_000_000.5, 1_000_000.5),
        ],
    )
    def test_rejects_operands_outside_range(self, operation, left, right, invalid):
        calculate = getattr(Calculator(), operation)
        with pytest.raises(InvalidInputException) as error:
            calculate(left, right)
        assert error.value.args == (invalid,)

    @pytest.mark.parametrize(
        ("operation", "left", "right", "expected"),
        [
            ("add", -1_000_000, 1_000_000, 0),
            ("add", 1_000_000, -1_000_000, 0),
            ("subtract", -1_000_000, 1_000_000, -2_000_000),
            ("subtract", 1_000_000, -1_000_000, 2_000_000),
            ("multiply", -1_000_000, 1_000_000, -1_000_000_000_000),
            ("multiply", 1_000_000, -1_000_000, -1_000_000_000_000),
            ("divide", -1_000_000, 1_000_000, -1),
            ("divide", 1_000_000, -1_000_000, -1),
        ],
    )
    def test_includes_boundary_operands(self, operation, left, right, expected):
        assert getattr(Calculator(), operation)(left, right) == expected



