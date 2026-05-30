from src.edge_agent.parsers import parse_dma_line, parse_optidist_line


def test_parse_optidist_line_first_drop_event_maps_name_and_run_id():
    parsed = parse_optidist_line("EVENT,FIRST_DROP,run=RUN-1,time_s=312")

    assert parsed["event_name"] == "first_drop_detected"
    assert parsed["run_id"] == "RUN-1"
    assert parsed["time_s"] == "312"


def test_parse_dma_line_density_extracts_variable_and_value():
    parsed = parse_dma_line("DMA,run=RUN-1,density=0.8452,temp=20.0")

    assert parsed["variable"] == "density"
    assert parsed["value"] == 0.8452
    assert parsed["unit"] == "g/cm3"


def test_parse_optidist_line_returns_empty_dict_for_malformed_input():
    assert parse_optidist_line("") == {}
    assert parse_optidist_line("EVENT") == {}
    assert parse_optidist_line("DMA,FIRST_DROP,run=RUN-1,time_s=312") == {}


def test_parse_dma_line_returns_empty_dict_for_malformed_input():
    assert parse_dma_line("") == {}
    assert parse_dma_line("DMA") == {}
    assert parse_dma_line("EVENT,run=RUN-1,density=0.8452") == {}
    assert parse_dma_line("DMA,run=RUN-1,temp=20.0") == {}
    assert parse_dma_line("DMA,run=RUN-1,density=bad") == {}
