from imap_processing.ena_maps.utils.naming import MappableInstrumentShortName

from mapping_tool.configuration import DataLevel
from mapping_tool.mapping_tool_descriptor import MappingToolDescriptor


def get_data_level_for_descriptor(descriptor: MappingToolDescriptor):
    if descriptor.instrument == MappableInstrumentShortName.GLOWS or descriptor.instrument == MappableInstrumentShortName.IDEX:
        return DataLevel.NA
    elif descriptor.survival_corrected == "sp" or "combined" == descriptor.sensor or descriptor.principal_data in (
            "spx", "spxnbs"):
        return DataLevel.L3
    else:
        return DataLevel.L2