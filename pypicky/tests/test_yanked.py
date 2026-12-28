import pytest

from pypicky.core import _file_link


@pytest.mark.parametrize('metadata, expected', [
    ({}, ''),
    ({'yanked': False, 'yanked_reason': None}, ''),
    ({'yanked': True}, ' data-yanked=""'),
    ({'yanked': True, 'yanked_reason': None}, ' data-yanked=""'),
    ({'yanked': True, 'yanked_reason': 'bad "wheel" & code'}, ' data-yanked="bad &quot;wheel&quot; &amp; code"'),
])
@pytest.mark.parametrize('requires_python', [None, '>=3.8,<4'])
def test_file_link(metadata, expected, requires_python):
    file = {
        'filename': 'example.tar.gz',
        'url': 'https://example.org/example.tar.gz',
        'digests': {'sha256': 'abc'},
        'requires_python': requires_python,
        **metadata,
    }
    if requires_python:
        expected = ' data-requires-python="&gt;=3.8,&lt;4"' + expected
    assert _file_link(file) == (
        f'    <a href="https://example.org/example.tar.gz#sha256=abc"{expected}>example.tar.gz</a><br/>\n'
    )
