"""مولّد تلقائياً — مكتبة feedgen لـ APL.

مكتبة feedgen للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية feedgen، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FEEDGEN_FUNCS = {
    "فيدجين_فيد_فيد_جينيراتور": "feedgen.feed.FeedGenerator",
    "فيدجين_فيد_فيد_جينيراتور_آخر_بويلد_تاريخ": "feedgen.feed.FeedGenerator.lastBuildDate",
    "فيدجين_فيد_فيد_جينيراتور_أضف_عنصر": "feedgen.feed.FeedGenerator.add_item",
    "فيدجين_فيد_فيد_جينيراتور_أضف_ينتري": "feedgen.feed.FeedGenerator.add_entry",
    "فيدجين_فيد_فيد_جينيراتور_اتوم_ملف": "feedgen.feed.FeedGenerator.atom_file",
    "فيدجين_فيد_فيد_جينيراتور_اتوم_نص": "feedgen.feed.FeedGenerator.atom_str",
    "فيدجين_فيد_فيد_جينيراتور_احذف_عنصر": "feedgen.feed.FeedGenerator.remove_item",
    "فيدجين_فيد_فيد_جينيراتور_احذف_ينتري": "feedgen.feed.FeedGenerator.remove_entry",
    "فيدجين_فيد_فيد_جينيراتور_اوثور": "feedgen.feed.FeedGenerator.author",
    "فيدجين_فيد_فيد_جينيراتور_بوب_تاريخ": "feedgen.feed.FeedGenerator.pubDate",
    "فيدجين_فيد_فيد_جينيراتور_تيتل": "feedgen.feed.FeedGenerator.title",
    "فيدجين_فيد_فيد_جينيراتور_جينيراتور": "feedgen.feed.FeedGenerator.generator",
    "فيدجين_فيد_فيد_جينيراتور_حمّل_يكستينسيون": "feedgen.feed.FeedGenerator.load_extension",
    "فيدجين_فيد_فيد_جينيراتور_دوكس": "feedgen.feed.FeedGenerator.docs",
    "فيدجين_فيد_فيد_جينيراتور_ديسكريبتيون": "feedgen.feed.FeedGenerator.description",
    "فيدجين_فيد_فيد_جينيراتور_راتينج": "feedgen.feed.FeedGenerator.rating",
    "فيدجين_فيد_فيد_جينيراتور_رس_ملف": "feedgen.feed.FeedGenerator.rss_file",
    "فيدجين_فيد_فيد_جينيراتور_رس_نص": "feedgen.feed.FeedGenerator.rss_str",
    "فيدجين_فيد_فيد_جينيراتور_ريجيستير_يكستينسيون": "feedgen.feed.FeedGenerator.register_extension",
    "فيدجين_فيد_فيد_جينيراتور_ريغتس": "feedgen.feed.FeedGenerator.rights",
    "فيدجين_فيد_فيد_جينيراتور_سكيب_أيام": "feedgen.feed.FeedGenerator.skipDays",
    "فيدجين_فيد_فيد_جينيراتور_سكيب_ساعات": "feedgen.feed.FeedGenerator.skipHours",
    "فيدجين_فيد_فيد_جينيراتور_سوبتيتل": "feedgen.feed.FeedGenerator.subtitle",
    "فيدجين_فيد_فيد_جينيراتور_عنصر": "feedgen.feed.FeedGenerator.item",
    "فيدجين_فيد_فيد_جينيراتور_كاتيجوري": "feedgen.feed.FeedGenerator.category",
    "فيدجين_فيد_فيد_جينيراتور_كلاود": "feedgen.feed.FeedGenerator.cloud",
    "فيدجين_فيد_فيد_جينيراتور_كوبيريغت": "feedgen.feed.FeedGenerator.copyright",
    "فيدجين_فيد_فيد_جينيراتور_كونتريبوتور": "feedgen.feed.FeedGenerator.contributor",
    "فيدجين_فيد_فيد_جينيراتور_لانجواج": "feedgen.feed.FeedGenerator.language",
    "فيدجين_فيد_فيد_جينيراتور_لوجو": "feedgen.feed.FeedGenerator.logo",
    "فيدجين_فيد_فيد_جينيراتور_لينك": "feedgen.feed.FeedGenerator.link",
    "فيدجين_فيد_فيد_جينيراتور_ماناجينج_يديتور": "feedgen.feed.FeedGenerator.managingEditor",
    "فيدجين_فيد_فيد_جينيراتور_مدة_حياة": "feedgen.feed.FeedGenerator.ttl",
    "فيدجين_فيد_فيد_جينيراتور_نص_ينبوت": "feedgen.feed.FeedGenerator.textInput",
    "فيدجين_فيد_فيد_جينيراتور_وبداتيد": "feedgen.feed.FeedGenerator.updated",
    "فيدجين_فيد_فيد_جينيراتور_ويب_ماستير": "feedgen.feed.FeedGenerator.webMaster",
    "فيدجين_فيد_فيد_جينيراتور_يد": "feedgen.feed.FeedGenerator.id",
    "فيدجين_فيد_فيد_جينيراتور_يكون": "feedgen.feed.FeedGenerator.icon",
    "فيدجين_فيد_فيد_جينيراتور_يماج": "feedgen.feed.FeedGenerator.image",
    "فيدجين_فيد_فيد_جينيراتور_ينتري": "feedgen.feed.FeedGenerator.entry",
    "فيدجين_وتيل_فورمات_RFC_2822": "feedgen.util.formatRFC2822",
    "فيدجين_وتيل_ينسور_فورمات": "feedgen.util.ensure_format",
    "فيدجين_يكست_أساس_أساس_يكستينسيون": "feedgen.ext.base.BaseExtension",
    "فيدجين_يكست_أساس_أساس_يكستينسيون_مدّد_اتوم": "feedgen.ext.base.BaseExtension.extend_atom",
    "فيدجين_يكست_أساس_أساس_يكستينسيون_مدّد_رس": "feedgen.ext.base.BaseExtension.extend_rss",
    "فيدجين_يكست_أساس_أساس_يكستينسيون_مدّد_نس": "feedgen.ext.base.BaseExtension.extend_ns",
    "فيدجين_يكست_أساس_أساس_ينتري_يكستينسيون": "feedgen.ext.base.BaseEntryExtension",
    "فيدجين_يكست_بودكاست_بودكاست_يكستينسيون": "feedgen.ext.podcast.PodcastExtension",
    "فيدجين_يكست_بودكاست_بودكاست_يكستينسيون_مدّد_رس": "feedgen.ext.podcast.PodcastExtension.extend_rss",
    "فيدجين_يكست_بودكاست_بودكاست_يكستينسيون_مدّد_نس": "feedgen.ext.podcast.PodcastExtension.extend_ns",
    "فيدجين_يكست_بودكاست_بودكاست_يكستينسيون_يتونيس_اوثور": "feedgen.ext.podcast.PodcastExtension.itunes_author",
    "فيدجين_يكست_بودكاست_بودكاست_يكستينسيون_يتونيس_بلوك": "feedgen.ext.podcast.PodcastExtension.itunes_block",
    "فيدجين_يكست_بودكاست_بودكاست_يكستينسيون_يتونيس_جديد_فيد_ورل": "feedgen.ext.podcast.PodcastExtension.itunes_new_feed_url",
    "فيدجين_يكست_بودكاست_بودكاست_يكستينسيون_يتونيس_سوبتيتل": "feedgen.ext.podcast.PodcastExtension.itunes_subtitle",
    "فيدجين_يكست_بودكاست_بودكاست_يكستينسيون_يتونيس_سوماري": "feedgen.ext.podcast.PodcastExtension.itunes_summary",
    "فيدجين_يكست_بودكاست_بودكاست_يكستينسيون_يتونيس_كاتيجوري": "feedgen.ext.podcast.PodcastExtension.itunes_category",
    "فيدجين_يكست_بودكاست_بودكاست_يكستينسيون_يتونيس_كومبليت": "feedgen.ext.podcast.PodcastExtension.itunes_complete",
    "فيدجين_يكست_بودكاست_بودكاست_يكستينسيون_يتونيس_ونير": "feedgen.ext.podcast.PodcastExtension.itunes_owner",
    "فيدجين_يكست_بودكاست_بودكاست_يكستينسيون_يتونيس_يكسبليسيت": "feedgen.ext.podcast.PodcastExtension.itunes_explicit",
    "فيدجين_يكست_بودكاست_بودكاست_يكستينسيون_يتونيس_يماج": "feedgen.ext.podcast.PodcastExtension.itunes_image",
    "فيدجين_يكست_بودكاست_ينتري_بودكاست_ينتري_يكستينسيون": "feedgen.ext.podcast_entry.PodcastEntryExtension",
    "فيدجين_يكست_بودكاست_ينتري_بودكاست_ينتري_يكستينسيون_مدّد_رس": "feedgen.ext.podcast_entry.PodcastEntryExtension.extend_rss",
    "فيدجين_يكست_بودكاست_ينتري_بودكاست_ينتري_يكستينسيون_يتونيس_اوثور": "feedgen.ext.podcast_entry.PodcastEntryExtension.itunes_author",
    "فيدجين_يكست_بودكاست_ينتري_بودكاست_ينتري_يكستينسيون_يتونيس_بلوك": "feedgen.ext.podcast_entry.PodcastEntryExtension.itunes_block",
    "فيدجين_يكست_بودكاست_ينتري_بودكاست_ينتري_يكستينسيون_يتونيس_دوراتيون": "feedgen.ext.podcast_entry.PodcastEntryExtension.itunes_duration",
    "فيدجين_يكست_بودكاست_ينتري_بودكاست_ينتري_يكستينسيون_يتونيس_سوبتيتل": "feedgen.ext.podcast_entry.PodcastEntryExtension.itunes_subtitle",
    "فيدجين_يكست_بودكاست_ينتري_بودكاست_ينتري_يكستينسيون_يتونيس_سوماري": "feedgen.ext.podcast_entry.PodcastEntryExtension.itunes_summary",
    "فيدجين_يكست_بودكاست_ينتري_بودكاست_ينتري_يكستينسيون_يتونيس_هل_كلوسيد_كابتيونيد": "feedgen.ext.podcast_entry.PodcastEntryExtension.itunes_is_closed_captioned",
    "فيدجين_يكست_بودكاست_ينتري_بودكاست_ينتري_يكستينسيون_يتونيس_وردير": "feedgen.ext.podcast_entry.PodcastEntryExtension.itunes_order",
    "فيدجين_يكست_بودكاست_ينتري_بودكاست_ينتري_يكستينسيون_يتونيس_يكسبليسيت": "feedgen.ext.podcast_entry.PodcastEntryExtension.itunes_explicit",
    "فيدجين_يكست_بودكاست_ينتري_بودكاست_ينتري_يكستينسيون_يتونيس_يماج": "feedgen.ext.podcast_entry.PodcastEntryExtension.itunes_image",
    "فيدجين_يكست_تورينت_تورينت_يكستينسيون": "feedgen.ext.torrent.TorrentExtension",
    "فيدجين_يكست_تورينت_تورينت_يكستينسيون_مدّد_نس": "feedgen.ext.torrent.TorrentExtension.extend_ns",
    "فيدجين_يكست_تورينت_تورينت_ينتري_يكستينسيون": "feedgen.ext.torrent.TorrentEntryExtension",
    "فيدجين_يكست_تورينت_تورينت_ينتري_يكستينسيون_بيرس": "feedgen.ext.torrent.TorrentEntryExtension.peers",
    "فيدجين_يكست_تورينت_تورينت_ينتري_يكستينسيون_سيدس": "feedgen.ext.torrent.TorrentEntryExtension.seeds",
    "فيدجين_يكست_تورينت_تورينت_ينتري_يكستينسيون_فيريفيد": "feedgen.ext.torrent.TorrentEntryExtension.verified",
    "فيدجين_يكست_تورينت_تورينت_ينتري_يكستينسيون_فيلينام": "feedgen.ext.torrent.TorrentEntryExtension.filename",
    "فيدجين_يكست_تورينت_تورينت_ينتري_يكستينسيون_كونتينتلينجث": "feedgen.ext.torrent.TorrentEntryExtension.contentlength",
    "فيدجين_يكست_تورينت_تورينت_ينتري_يكستينسيون_مدّد_رس": "feedgen.ext.torrent.TorrentEntryExtension.extend_rss",
    "فيدجين_يكست_تورينت_تورينت_ينتري_يكستينسيون_ينفوهاش": "feedgen.ext.torrent.TorrentEntryExtension.infohash",
    "فيدجين_يكست_دك_دك_أساس_يكستينسيون": "feedgen.ext.dc.DcBaseExtension",
    "فيدجين_يكست_دك_دك_أساس_يكستينسيون_دك_بوبليشير": "feedgen.ext.dc.DcBaseExtension.dc_publisher",
    "فيدجين_يكست_دك_دك_أساس_يكستينسيون_دك_تاريخ": "feedgen.ext.dc.DcBaseExtension.dc_date",
    "فيدجين_يكست_دك_دك_أساس_يكستينسيون_دك_تيتل": "feedgen.ext.dc.DcBaseExtension.dc_title",
    "فيدجين_يكست_دك_دك_أساس_يكستينسيون_دك_ديسكريبتيون": "feedgen.ext.dc.DcBaseExtension.dc_description",
    "فيدجين_يكست_دك_دك_أساس_يكستينسيون_دك_ريغتس": "feedgen.ext.dc.DcBaseExtension.dc_rights",
    "فيدجين_يكست_دك_دك_أساس_يكستينسيون_دك_ريلاتيون": "feedgen.ext.dc.DcBaseExtension.dc_relation",
    "فيدجين_يكست_دك_دك_أساس_يكستينسيون_دك_ساورك": "feedgen.ext.dc.DcBaseExtension.dc_source",
    "فيدجين_يكست_دك_دك_أساس_يكستينسيون_دك_سوبجيكت": "feedgen.ext.dc.DcBaseExtension.dc_subject",
    "فيدجين_يكست_دك_دك_أساس_يكستينسيون_دك_فورمات": "feedgen.ext.dc.DcBaseExtension.dc_format",
    "فيدجين_يكست_دك_دك_أساس_يكستينسيون_دك_كريتور": "feedgen.ext.dc.DcBaseExtension.dc_creator",
    "فيدجين_يكست_دك_دك_أساس_يكستينسيون_دك_كوفيراج": "feedgen.ext.dc.DcBaseExtension.dc_coverage",
    "فيدجين_يكست_دك_دك_أساس_يكستينسيون_دك_كونتريبوتور": "feedgen.ext.dc.DcBaseExtension.dc_contributor",
    "فيدجين_يكست_دك_دك_أساس_يكستينسيون_دك_لانجواج": "feedgen.ext.dc.DcBaseExtension.dc_language",
    "فيدجين_يكست_دك_دك_أساس_يكستينسيون_دك_نوع": "feedgen.ext.dc.DcBaseExtension.dc_type",
    "فيدجين_يكست_دك_دك_أساس_يكستينسيون_دك_يدينتيفير": "feedgen.ext.dc.DcBaseExtension.dc_identifier",
    "فيدجين_يكست_دك_دك_أساس_يكستينسيون_مدّد_اتوم": "feedgen.ext.dc.DcBaseExtension.extend_atom",
    "فيدجين_يكست_دك_دك_أساس_يكستينسيون_مدّد_رس": "feedgen.ext.dc.DcBaseExtension.extend_rss",
    "فيدجين_يكست_دك_دك_أساس_يكستينسيون_مدّد_نس": "feedgen.ext.dc.DcBaseExtension.extend_ns",
    "فيدجين_يكست_دك_دك_يكستينسيون": "feedgen.ext.dc.DcExtension",
    "فيدجين_يكست_دك_دك_ينتري_يكستينسيون": "feedgen.ext.dc.DcEntryExtension",
    "فيدجين_يكست_دك_دك_ينتري_يكستينسيون_مدّد_اتوم": "feedgen.ext.dc.DcEntryExtension.extend_atom",
    "فيدجين_يكست_دك_دك_ينتري_يكستينسيون_مدّد_رس": "feedgen.ext.dc.DcEntryExtension.extend_rss",
    "فيدجين_يكست_سينديكاتيون_سينديكاتيون_يكستينسيون": "feedgen.ext.syndication.SyndicationExtension",
    "فيدجين_يكست_سينديكاتيون_سينديكاتيون_يكستينسيون_حدّث_أساس": "feedgen.ext.syndication.SyndicationExtension.update_base",
    "فيدجين_يكست_سينديكاتيون_سينديكاتيون_يكستينسيون_حدّث_بيريود": "feedgen.ext.syndication.SyndicationExtension.update_period",
    "فيدجين_يكست_سينديكاتيون_سينديكاتيون_يكستينسيون_حدّث_فريكوينسي": "feedgen.ext.syndication.SyndicationExtension.update_frequency",
    "فيدجين_يكست_سينديكاتيون_سينديكاتيون_يكستينسيون_مدّد_رس": "feedgen.ext.syndication.SyndicationExtension.extend_rss",
    "فيدجين_يكست_سينديكاتيون_سينديكاتيون_يكستينسيون_مدّد_نس": "feedgen.ext.syndication.SyndicationExtension.extend_ns",
    "فيدجين_يكست_سينديكاتيون_سينديكاتيون_ينتري_يكستينسيون": "feedgen.ext.syndication.SyndicationEntryExtension",
    "فيدجين_ينتري_فيد_ينتري": "feedgen.entry.FeedEntry",
    "فيدجين_ينتري_فيد_ينتري_اتوم_ينتري": "feedgen.entry.FeedEntry.atom_entry",
    "فيدجين_ينتري_فيد_ينتري_اوثور": "feedgen.entry.FeedEntry.author",
    "فيدجين_ينتري_فيد_ينتري_بوبدات": "feedgen.entry.FeedEntry.pubdate",
    "فيدجين_ينتري_فيد_ينتري_بوبليشيد": "feedgen.entry.FeedEntry.published",
    "فيدجين_ينتري_فيد_ينتري_تيتل": "feedgen.entry.FeedEntry.title",
    "فيدجين_ينتري_فيد_ينتري_جويد": "feedgen.entry.FeedEntry.guid",
    "فيدجين_ينتري_فيد_ينتري_حمّل_يكستينسيون": "feedgen.entry.FeedEntry.load_extension",
    "فيدجين_ينتري_فيد_ينتري_ديسكريبتيون": "feedgen.entry.FeedEntry.description",
    "فيدجين_ينتري_فيد_ينتري_رس_ينتري": "feedgen.entry.FeedEntry.rss_entry",
    "فيدجين_ينتري_فيد_ينتري_ريجيستير_يكستينسيون": "feedgen.entry.FeedEntry.register_extension",
    "فيدجين_ينتري_فيد_ينتري_ريغتس": "feedgen.entry.FeedEntry.rights",
    "فيدجين_ينتري_فيد_ينتري_سوماري": "feedgen.entry.FeedEntry.summary",
    "فيدجين_ينتري_فيد_ينتري_كاتيجوري": "feedgen.entry.FeedEntry.category",
    "فيدجين_ينتري_فيد_ينتري_كومينتس": "feedgen.entry.FeedEntry.comments",
    "فيدجين_ينتري_فيد_ينتري_كونتريبوتور": "feedgen.entry.FeedEntry.contributor",
    "فيدجين_ينتري_فيد_ينتري_كونتينت": "feedgen.entry.FeedEntry.content",
    "فيدجين_ينتري_فيد_ينتري_لينك": "feedgen.entry.FeedEntry.link",
    "فيدجين_ينتري_فيد_ينتري_مدة_حياة": "feedgen.entry.FeedEntry.ttl",
    "فيدجين_ينتري_فيد_ينتري_وبداتيد": "feedgen.entry.FeedEntry.updated",
    "فيدجين_ينتري_فيد_ينتري_يد": "feedgen.entry.FeedEntry.id",
    "فيدجين_ينتري_فيد_ينتري_ينكلوسور": "feedgen.entry.FeedEntry.enclosure",
}

FEEDGEN_CONSTS = {
    "فيدجين_يكست_تورينت_تورينت_NS": "feedgen.ext.torrent.TORRENT_NS",
    "فيدجين_يكست_سينديكاتيون_سينديكاتيون_NS": "feedgen.ext.syndication.SYNDICATION_NS",
}

IMPORT_MODULES = ['feedgen', 'feedgen.entry', 'feedgen.ext.base', 'feedgen.ext.dc', 'feedgen.ext.podcast', 'feedgen.ext.podcast_entry', 'feedgen.ext.syndication', 'feedgen.ext.torrent', 'feedgen.feed', 'feedgen.util']
IMPORT_CHECK = r"(?<![\w.])(?:feedgen)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FEEDGEN_HELP = [
    "# feedgen - مكتبة feedgen للغة APL",
]

_FEEDGEN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _feedgen_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FEEDGEN_CONSTS:
        return FEEDGEN_CONSTS[word]
    if word in FEEDGEN_FUNCS:
        return FEEDGEN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FEEDGEN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FEEDGEN_TOKEN.sub(_feedgen_replace, text)
