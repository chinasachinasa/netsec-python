from p2_practice import parse_interface_output


def test_parse_normal_interface(tmp_path):
    sample_file = tmp_path / "sample.txt"

    sample_file.write_text(
        "GigabitEthernet0/0 192.168.1.1 YES manual up up\n"
    )

    result = parse_interface_output(sample_file)

    assert len(result) == 1
    assert result[0]["interface"] == "GigabitEthernet0/0"
    assert result[0]["ip_address"] == "192.168.1.1"
    assert result[0]["status"] == "up"
    assert result[0]["protocol"] == "up"


def test_parse_multiword_status(tmp_path):
    sample_file = tmp_path / "admin_down.txt"

    sample_file.write_text(
        "GigabitEthernet0/2 unassigned YES unset administratively down down\n"
    )

    result = parse_interface_output(sample_file)

    assert len(result) == 1
    assert result[0]["status"] == "administratively down"
    assert result[0]["protocol"] == "down"



def test_parse_empty_file(tmp_path):
    sample_file = tmp_path / "empty.txt"

    sample_file.write_text("")

    result = parse_interface_output(sample_file)

    assert result == []