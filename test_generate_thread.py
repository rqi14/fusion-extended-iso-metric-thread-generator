#!/usr/bin/env python3
"""
Unit tests for ISO Metric Thread Generator.

Tests cover:
- Individual thread calculations
- XML generation matching reference file
- Edge cases and input validation
"""

import os
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from generate_thread import (
    calculate_external_thread_6g,
    calculate_internal_thread_6h,
    generate_thread_designation,
    generate_xml,
    generate_reference_xml,
    format_size,
)


class TestFormatSize(unittest.TestCase):
    """Test the format_size helper function."""

    def test_whole_number(self):
        """Whole numbers should not have decimal point."""
        self.assertEqual(format_size(12.0), '12')
        self.assertEqual(format_size(27.0), '27')

    def test_half_number(self):
        """Half numbers should show .5"""
        self.assertEqual(format_size(12.5), '12.5')
        self.assertEqual(format_size(15.5), '15.5')


class TestExternalThread6g(unittest.TestCase):
    """Test external thread (6g class) calculations."""

    def test_m12_pitch_0_5(self):
        """Test M12x0.5 external thread."""
        result = calculate_external_thread_6g(12.0, 0.5)
        self.assertAlmostEqual(result['MajorDia'], 11.927, places=3)
        self.assertAlmostEqual(result['PitchDia'], 11.6175, places=3)
        self.assertAlmostEqual(result['MinorDia'], 11.3555, places=3)

    def test_m12_pitch_1_0(self):
        """Test M12x1.0 external thread."""
        result = calculate_external_thread_6g(12.0, 1.0)
        self.assertAlmostEqual(result['MajorDia'], 11.884, places=3)
        self.assertAlmostEqual(result['PitchDia'], 11.265, places=3)
        self.assertAlmostEqual(result['MinorDia'], 10.7405, places=3)

    def test_m12_pitch_2_0(self):
        """Test M12x2.0 external thread."""
        result = calculate_external_thread_6g(12.0, 2.0)
        self.assertAlmostEqual(result['MajorDia'], 11.822, places=3)
        self.assertAlmostEqual(result['PitchDia'], 10.583, places=3)
        self.assertAlmostEqual(result['MinorDia'], 9.534, places=3)

    def test_m20_pitch_0_5(self):
        """Test M20x0.5 external thread."""
        result = calculate_external_thread_6g(20.0, 0.5)
        self.assertAlmostEqual(result['MajorDia'], 19.927, places=3)
        self.assertAlmostEqual(result['PitchDia'], 19.6175, places=3)
        self.assertAlmostEqual(result['MinorDia'], 19.3555, places=3)


class TestInternalThread6H(unittest.TestCase):
    """Test internal thread (6H class) calculations."""

    def test_m12_pitch_0_5(self):
        """Test M12x0.5 internal thread."""
        result = calculate_internal_thread_6h(12.0, 0.5)
        self.assertAlmostEqual(result['MajorDia'], 12.086, places=3)
        self.assertAlmostEqual(result['PitchDia'], 11.725, places=3)
        self.assertAlmostEqual(result['MinorDia'], 11.529, places=3)
        self.assertAlmostEqual(result['TapDrill'], 11.5, places=1)

    def test_m12_pitch_1_0(self):
        """Test M12x1.0 internal thread."""
        result = calculate_internal_thread_6h(12.0, 1.0)
        self.assertAlmostEqual(result['MajorDia'], 12.152, places=3)
        self.assertAlmostEqual(result['PitchDia'], 11.43, places=3)
        self.assertAlmostEqual(result['MinorDia'], 11.035, places=3)
        self.assertAlmostEqual(result['TapDrill'], 11.0, places=1)

    def test_m12_pitch_2_0(self):
        """Test M12x2.0 internal thread."""
        result = calculate_internal_thread_6h(12.0, 2.0)
        self.assertAlmostEqual(result['MajorDia'], 12.2505, places=3)
        self.assertAlmostEqual(result['PitchDia'], 10.807, places=3)
        self.assertAlmostEqual(result['MinorDia'], 10.0225, places=3)
        self.assertAlmostEqual(result['TapDrill'], 10.0, places=1)

    def test_m15_5_pitch_1_0(self):
        """Test M15.5x1.0 internal thread."""
        result = calculate_internal_thread_6h(15.5, 1.0)
        self.assertAlmostEqual(result['MajorDia'], 15.652, places=3)
        self.assertAlmostEqual(result['PitchDia'], 14.93, places=3)
        self.assertAlmostEqual(result['MinorDia'], 14.535, places=3)
        self.assertAlmostEqual(result['TapDrill'], 14.5, places=1)


class TestThreadDesignation(unittest.TestCase):
    """Test combined thread designation generation."""

    def test_generates_both_threads(self):
        """Test that both external and internal threads are generated."""
        external, internal = generate_thread_designation(12.0, 1.0)

        self.assertIn('MajorDia', external)
        self.assertIn('PitchDia', external)
        self.assertIn('MinorDia', external)

        self.assertIn('MajorDia', internal)
        self.assertIn('PitchDia', internal)
        self.assertIn('MinorDia', internal)
        self.assertIn('TapDrill', internal)


class TestXMLGeneration(unittest.TestCase):
    """Test XML generation functionality."""

    def test_basic_xml_structure(self):
        """Test that generated XML has correct structure."""
        xml_content = generate_xml(
            name='Test Thread',
            custom_name='Test Custom',
            min_size=12.0,
            max_size=12.0,
            size_increment=0.5,
            pitches=[0.5],
            sort_order=1
        )

        # Parse the XML
        root = ET.fromstring(xml_content)

        self.assertEqual(root.tag, 'ThreadType')
        self.assertEqual(root.find('Name').text, 'Test Thread')
        self.assertEqual(root.find('CustomName').text, 'Test Custom')
        self.assertEqual(root.find('Unit').text, 'mm')
        self.assertEqual(root.find('Angle').text, '60')
        self.assertEqual(root.find('SortOrder').text, '1')

    def test_thread_size_content(self):
        """Test that thread size elements have correct content."""
        xml_content = generate_xml(
            name='Test',
            custom_name='Test',
            min_size=12.0,
            max_size=12.0,
            size_increment=0.5,
            pitches=[0.5],
            sort_order=1
        )

        root = ET.fromstring(xml_content)
        thread_size = root.find('ThreadSize')

        self.assertIsNotNone(thread_size)
        self.assertEqual(thread_size.find('Size').text, '12')

        designation = thread_size.find('Designation')
        self.assertIsNotNone(designation)
        self.assertEqual(designation.find('ThreadDesignation').text, 'M12x0.5')
        self.assertEqual(designation.find('Pitch').text, '0.5000')

    def test_multiple_sizes(self):
        """Test generation with multiple sizes."""
        xml_content = generate_xml(
            name='Test',
            custom_name='Test',
            min_size=12.0,
            max_size=13.0,
            size_increment=0.5,
            pitches=[0.5],
            sort_order=1
        )

        root = ET.fromstring(xml_content)
        thread_sizes = root.findall('ThreadSize')

        self.assertEqual(len(thread_sizes), 3)  # 12, 12.5, 13

        sizes = [ts.find('Size').text for ts in thread_sizes]
        self.assertEqual(sizes, ['12', '12.5', '13'])

    def test_multiple_pitches(self):
        """Test generation with multiple pitches."""
        xml_content = generate_xml(
            name='Test',
            custom_name='Test',
            min_size=12.0,
            max_size=12.0,
            size_increment=0.5,
            pitches=[0.5, 1.0, 2.0],
            sort_order=1
        )

        root = ET.fromstring(xml_content)
        thread_size = root.find('ThreadSize')
        designations = thread_size.findall('Designation')

        self.assertEqual(len(designations), 3)

        pitches = [d.find('Pitch').text for d in designations]
        self.assertEqual(pitches, ['0.5000', '1.0000', '2.0000'])


class TestReferenceXMLMatch(unittest.TestCase):
    """Test that generated XML matches the reference file exactly."""

    @classmethod
    def setUpClass(cls):
        """Load reference XML file."""
        cls.reference_path = Path(__file__).parent / 'example' / 'ISOMetricOpticalGenerated.xml'
        if cls.reference_path.exists():
            with open(cls.reference_path, 'r', encoding='utf-8') as f:
                cls.reference_content = f.read()
            cls.reference_root = ET.parse(cls.reference_path).getroot()
            cls.has_reference = True
        else:
            cls.has_reference = False

    def test_reference_file_exists(self):
        """Verify reference file exists for testing."""
        self.assertTrue(
            self.has_reference,
            f"Reference file not found at {self.reference_path}"
        )

    def test_header_matches(self):
        """Test that header elements match reference."""
        if not self.has_reference:
            self.skipTest("Reference file not available")

        generated = generate_reference_xml()
        gen_root = ET.fromstring(generated)

        self.assertEqual(
            gen_root.find('Name').text,
            self.reference_root.find('Name').text
        )
        self.assertEqual(
            gen_root.find('CustomName').text,
            self.reference_root.find('CustomName').text
        )
        self.assertEqual(
            gen_root.find('Unit').text,
            self.reference_root.find('Unit').text
        )
        self.assertEqual(
            gen_root.find('Angle').text,
            self.reference_root.find('Angle').text
        )

    def test_all_thread_values_match(self):
        """Test that all thread values match reference within tolerance."""
        if not self.has_reference:
            self.skipTest("Reference file not available")

        generated = generate_reference_xml()
        gen_root = ET.fromstring(generated)

        ref_sizes = self.reference_root.findall('ThreadSize')
        gen_sizes = gen_root.findall('ThreadSize')

        self.assertEqual(len(gen_sizes), len(ref_sizes),
                        "Number of thread sizes doesn't match")

        for ref_size, gen_size in zip(ref_sizes, gen_sizes):
            size = ref_size.find('Size').text
            self.assertEqual(
                gen_size.find('Size').text, size,
                f"Size mismatch at {size}"
            )

            ref_desigs = ref_size.findall('Designation')
            gen_desigs = gen_size.findall('Designation')

            self.assertEqual(
                len(gen_desigs), len(ref_desigs),
                f"Number of designations doesn't match for size {size}"
            )

            for ref_desig, gen_desig in zip(ref_desigs, gen_desigs):
                thread_desig = ref_desig.find('ThreadDesignation').text

                self.assertEqual(
                    gen_desig.find('ThreadDesignation').text,
                    thread_desig,
                    f"Thread designation mismatch"
                )

                ref_threads = ref_desig.findall('Thread')
                gen_threads = gen_desig.findall('Thread')

                for ref_thread, gen_thread in zip(ref_threads, gen_threads):
                    gender = ref_thread.find('Gender').text

                    # Check all diameter values
                    for dim in ['MajorDia', 'PitchDia', 'MinorDia']:
                        ref_val = float(ref_thread.find(dim).text)
                        gen_val = float(gen_thread.find(dim).text)

                        self.assertAlmostEqual(
                            gen_val, ref_val, places=4,
                            msg=f"{thread_desig} {gender} {dim}: "
                                f"expected {ref_val}, got {gen_val}"
                        )

                    # Check tap drill for internal threads
                    if gender == 'internal':
                        ref_tap = float(ref_thread.find('TapDrill').text)
                        gen_tap = float(gen_thread.find('TapDrill').text)

                        self.assertAlmostEqual(
                            gen_tap, ref_tap, places=4,
                            msg=f"{thread_desig} TapDrill: "
                                f"expected {ref_tap}, got {gen_tap}"
                        )


class TestEdgeCases(unittest.TestCase):
    """Test edge cases and boundary conditions."""

    def test_single_size(self):
        """Test generation with single size."""
        xml_content = generate_xml(
            name='Test',
            custom_name='Test',
            min_size=15.0,
            max_size=15.0,
            size_increment=0.5,
            pitches=[1.0],
            sort_order=1
        )

        root = ET.fromstring(xml_content)
        thread_sizes = root.findall('ThreadSize')
        self.assertEqual(len(thread_sizes), 1)

    def test_large_size_range(self):
        """Test generation with large size range."""
        xml_content = generate_xml(
            name='Test',
            custom_name='Test',
            min_size=5.0,
            max_size=100.0,
            size_increment=0.5,
            pitches=[1.0],
            sort_order=1
        )

        root = ET.fromstring(xml_content)
        thread_sizes = root.findall('ThreadSize')
        # 5 to 100 in 0.5 increments = 191 sizes
        self.assertEqual(len(thread_sizes), 191)

    def test_small_pitch(self):
        """Test generation with small pitch."""
        result = calculate_external_thread_6g(10.0, 0.5)
        self.assertTrue(result['MinorDia'] < result['PitchDia'] < result['MajorDia'])

    def test_large_pitch(self):
        """Test generation with large pitch."""
        result = calculate_external_thread_6g(50.0, 2.0)
        self.assertTrue(result['MinorDia'] < result['PitchDia'] < result['MajorDia'])


class TestThreadConsistency(unittest.TestCase):
    """Test thread dimension consistency and sanity."""

    def test_diameter_ordering(self):
        """Major > Pitch > Minor for external threads."""
        for size in [12, 15, 20, 25]:
            for pitch in [0.5, 1.0, 2.0]:
                result = calculate_external_thread_6g(float(size), pitch)
                self.assertGreater(result['MajorDia'], result['PitchDia'],
                                 f"M{size}x{pitch}: Major should > Pitch")
                self.assertGreater(result['PitchDia'], result['MinorDia'],
                                 f"M{size}x{pitch}: Pitch should > Minor")

    def test_internal_larger_than_external(self):
        """Internal thread diameters should be larger than external."""
        for size in [12, 15, 20, 25]:
            for pitch in [0.5, 1.0, 2.0]:
                ext = calculate_external_thread_6g(float(size), pitch)
                int_t = calculate_internal_thread_6h(float(size), pitch)

                self.assertGreater(int_t['MajorDia'], ext['MajorDia'],
                                 f"M{size}x{pitch}: Internal major > external")
                self.assertGreater(int_t['PitchDia'], ext['PitchDia'],
                                 f"M{size}x{pitch}: Internal pitch > external")

    def test_tap_drill_reasonable(self):
        """Tap drill should be close to internal minor diameter."""
        for size in [12, 15, 20, 25]:
            for pitch in [0.5, 1.0, 2.0]:
                result = calculate_internal_thread_6h(float(size), pitch)
                # Tap drill should be within 0.5mm of minor diameter
                self.assertAlmostEqual(
                    result['TapDrill'],
                    round(result['MinorDia'] * 2) / 2,
                    places=1,
                    msg=f"M{size}x{pitch}: Tap drill should be rounded minor"
                )


if __name__ == '__main__':
    unittest.main(verbosity=2)
