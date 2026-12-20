from app.chunking.chunking import chunk_text
from app.chunking.config import chunk_size, overlap

chunk_size = chunk_size
overlap = overlap

def test_chunker():

    text = """Dr. Elena Vasquez had been staring at the spectrometer for eleven hours when the numbers finally made sense.

The sample was unremarkable on its face: a sliver of lunar regolith, brought back on the Artemis IV mission and catalogued as regolith sample 7-22, Mare Imbrium. For three weeks it had sat in her cleanroom at the University of Texas at Austin, waiting for its turn under the mass spectrometer while higher-priority samples—oxygen-bearing minerals, potential water-ice cores—got their analyses first.

But Elena couldnt stop thinking about the anomaly.

It had started as a footnote in the preliminary scan. A tiny peak in the mass spectrum that didnt match any known mineral compound. Shed assumed it was contamination—outgassing from the sample capsule, or a trace of the spacecrafts fuel. Standard noise.

Then she ran the scan again. And again. The peak stayed.

By the time she called Dr. Rajan Mehta, her colleague in planetary chemistry, it was 2 a.m. on a Tuesday.

Youre telling me, Rajan said, his voice thick with sleep, that theres a molecular signature in lunar soil that doesnt correspond to anything in the database?

Im telling you its there. Reproducible. Three runs, same mass-to-charge ratio, same intensity. Its not noise.

They spent the next forty-eight hours building a case. They ran the sample through infrared spectroscopy, X-ray diffraction, and a second mass spec at the University of Arizona. Every method confirmed the same thing: the regolith contained a compound that should not exist on the Moon. Not because it was exotic—its constituent atoms were common, carbon, oxygen, nitrogen, hydrogen—but because of its structure. The molecular geometry was too regular, too intentional, for a natural abiotic process.

It was, as far as they could determine, a synthetic polymer.

The paper they submitted to Nature was titled Detection of an Unnatural Organic Compound in Lunar Regolith Sample 7-22. It was 14 pages of careful, hedged language. They did not say life. They did not say intelligent origin. They said: The molecular architecture of the compound is inconsistent with known abiotic formation pathways on the lunar surface. Further investigation is warranted.

The paper went live on a Friday morning. By Monday, it had been downloaded 40,000 times.

The phone calls started on Tuesday.

They came from NASA, from the European Space Agency, from three defense departments, from a biotech firm in Shenzhen, from a journalist at The Guardian who asked, with a calmness that was somehow more alarming than the angry ones, Are you prepared to say this is artificial?

Elena declined all interviews. Rajan gave one, to Scientific American, in which he repeated the papers language exactly and added: We are not making claims beyond the data. The data are extraordinary. The data are also, at present, a single sample.

A single sample.

That phrase became the crux of everything. Because the rest of the 7-22 batch had been consumed in earlier analyses. The original capsule was empty. There was no second sample to test, no cross-check, no way to rule out a one-off contamination event that had happened, say, during the return journey.

Elena knew this. She had written it in the paper. But knowing it and living it were different things. Every night she lay awake replaying the spectrometers hum, the tiny green trace on the screen, the moment the peak had resolved into shape. She had seen it. It had been there.

Three months after publication, a second sample arrived. Not from the Moon. From a private lunar lander operated by a consortium of aerospace companies, which had touched down in Mare Serenitatis and returned a small jar of soil as a scientific goodwill gesture.

The consortiums public relations team sent Elena a polite email asking if she would be available to analyze the sample at your convenience.

She was not at her convenience. She was at the edge of something she could not yet name, and the weight of it was changing the shape of her days.

She analyzed the sample.

The peak was there.

She sat in the cleanroom for a long time after the third run, listening to the HVAC system cycle, watching the dust motes drift in the blue light of the spectrometers display. The compound was in two samples from two different landing sites, 300 miles apart. The probability of independent contamination events producing the same molecular signature was, she calculated, vanishingly small.

She picked up the phone. She dialed Rajan.

Its in the second sample too, she said.

A pause. Then: Okay.

Okay.

They both knew what okay meant. It meant the hedged language was no longer sufficient. It meant the phrase further investigation is warranted had been superseded by something larger, something that would require not just two scientists in a cleanroom but a coordinated international effort, new missions, new instruments, new questions.

It meant the Moon had a secret, and the secret was in the dirt.

Elena hung up the phone. She walked to the window. Outside, the Texas sky was dark and star-thick, and somewhere up there, silent and ancient, the Moon hung in its orbit, holding its small, impossible truth in its gray soil.

She went back to the lab. There was more to do.
"""

    chunks = chunk_text(text, chunk_size, overlap)

    # Check return type
    assert isinstance(chunks, list)

    # Check chunks were generated
    assert len(chunks) > 0

    # Every chunk must be a string
    assert all(isinstance(chunk, str) for chunk in chunks)

    # No chunk should exceed the specified size
    assert all(len(chunk) <= chunk_size for chunk in chunks)

    # First chunk should start with the original text
    assert chunks[0] == text[:chunk_size]

    # Check overlap between consecutive chunks
    for i in range(len(chunks) - 1):
        assert chunks[i][-overlap:] == chunks[i + 1][:overlap]

    print(chunks)