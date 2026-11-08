"""Bioschemas metadata for the book's pages.

A page that has a ``bioschemas:`` block in its front matter gets a JSON-LD
``<script>`` in its ``<head>``, following the Bioschemas TrainingMaterial
1.0-RELEASE profile, so that TeSS, Taxila.nl and search engines can harvest it.
Pages without the block get nothing. See "Annotating a page" in the README.

Front matter keys (all under ``bioschemas:``):

- ``description`` (required), ``keywords`` (list, required); ``name`` defaults
  to the page title;
- ``about``: EDAM topic codes, such as ``topic_0080``;
- ``teaches``, ``competencyRequired``: lists of text;
- ``timeRequired``: ISO 8601 duration, such as ``PT2H30M``;
- ``learningResourceType``: list of text;
- ``isPartOf``, ``hasPart``: page names (``blast/index``), turned into links
  with the page's title and URL;
- ``authors``: keys of ``bioschemas_people`` in ``_config.yml``; defaults to
  ``bioschemas_default_authors``;
- ``extra``: any other schema.org properties, copied as they are.

Shared values (licence, provider, audience, people) live in ``_config.yml``.
"""
import json

EDAM = "http://edamontology.org/"
PROFILE = "https://bioschemas.org/profiles/TrainingMaterial/1.0-RELEASE"
PASS_THROUGH = (
    "teaches",
    "competencyRequired",
    "timeRequired",
    "learningResourceType",
    "educationalLevel",
)


def _url(app, docname):
    base = app.config.html_baseurl.rstrip("/")
    if docname == app.config.root_doc:
        return base + "/"
    return f"{base}/{docname}.html"


def _title(app, docname):
    node = app.env.titles.get(docname)
    return node.astext() if node is not None else docname


def _ref(app, docname):
    return {
        "@type": "LearningResource",
        "@id": _url(app, docname),
        "url": _url(app, docname),
        "name": _title(app, docname),
    }


def _person(app, key):
    try:
        return {"@type": "Person", **app.config.bioschemas_people[key]}
    except KeyError:
        raise KeyError(f"bioschemas: unknown person '{key}'; add it to bioschemas_people")


def build(app, docname, bs):
    url = _url(app, docname)
    data = {
        "@context": "https://schema.org",
        "@type": "LearningResource",
        "dct:conformsTo": {"@id": PROFILE, "@type": "CreativeWork"},
        "@id": url,
        "url": url,
        "name": bs.get("name", _title(app, docname)),
        "description": bs["description"],
        "keywords": ", ".join(bs["keywords"]),
        "inLanguage": "en",
        "isAccessibleForFree": True,
    }
    if "about" in bs:
        data["about"] = [
            {
                "@type": "DefinedTerm",
                "@id": EDAM + code,
                "inDefinedTermSet": "http://edamontology.org",
                "termCode": code,
            }
            for code in bs["about"]
        ]
    for key in PASS_THROUGH:
        if key in bs:
            data[key] = bs[key]
    for key in ("isPartOf", "hasPart"):
        if key in bs:
            refs = bs[key] if isinstance(bs[key], list) else [bs[key]]
            data[key] = [_ref(app, r) for r in refs]
    authors = bs.get("authors", app.config.bioschemas_default_authors)
    data["author"] = [_person(app, a) for a in authors]
    data.update(app.config.bioschemas_defaults)
    data.update(bs.get("extra", {}))
    return data


def add_jsonld(app, pagename, templatename, context, doctree):
    bs = app.env.metadata.get(pagename, {}).get("bioschemas")
    if not bs:
        return
    if isinstance(bs, str):
        bs = json.loads(bs)
    data = build(app, pagename, bs)
    script = json.dumps(data, indent=1, ensure_ascii=False).replace("</", "<\\/")
    tag = f'<script type="application/ld+json">\n{script}\n</script>\n'
    context["metatags"] = context.get("metatags", "") + tag


def setup(app):
    app.add_config_value("bioschemas_people", {}, "html")
    app.add_config_value("bioschemas_default_authors", [], "html")
    app.add_config_value("bioschemas_defaults", {}, "html")
    app.connect("html-page-context", add_jsonld)
    return {"parallel_read_safe": True, "parallel_write_safe": True}
