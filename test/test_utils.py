import unittest

from imap_processing.ena_maps.utils.naming import MappableInstrumentShortName

from mapping_tool.configuration import DataLevel
from mapping_tool.utils import get_data_level_for_descriptor
from test.test_builders import create_map_descriptor


class TestUtils(unittest.TestCase):
    def test_get_data_level_for_descriptor_returns_correct_data_level(self):
        sp_descriptor = create_map_descriptor(survival_corrected="sp")
        combined_descriptor = create_map_descriptor(sensor="combined")
        spx_descriptor = create_map_descriptor(principal_data="spx")
        glows_descriptor = create_map_descriptor(instrument=MappableInstrumentShortName.GLOWS)
        idex_descriptor = create_map_descriptor(instrument=MappableInstrumentShortName.IDEX)
        l2_nsp_descriptor = create_map_descriptor(survival_corrected="nsp")

        cases = [
            (sp_descriptor, DataLevel.L3),
            (combined_descriptor, DataLevel.L3),
            (spx_descriptor, DataLevel.L3),
            (glows_descriptor, DataLevel.NA),
            (idex_descriptor, DataLevel.NA),
            (l2_nsp_descriptor, DataLevel.L2),
        ]

        for descriptor, expected_data_level in cases:
            with self.subTest(descriptor.to_string()):
                actual_data_level = get_data_level_for_descriptor(descriptor)
                self.assertEqual(expected_data_level, actual_data_level)
