import yfinance as yf
import pandas as pd
import json
import os
from datetime import datetime

START = "2000-01-01"
END = datetime.today().strftime("%Y-%m-%d")
PROGRESS_FILE = os.path.expanduser("~/Desktop/screener_progress.json")
OUTPUT_FILE = os.path.expanduser("~/Desktop/screener/index.html")

TICKERS = [
    "AAPL","MSFT","NVDA","AVGO","ORCL","CRM","ACN","IBM","TXN","QCOM",
    "AMD","NOW","INTU","AMAT","ADI","MU","LRCX","KLAC","SNPS","CDNS",
    "MCHP","NXPI","ON","SWKS","QRVO","HPQ","HPE","DELL","NTAP","CSCO",
    "CTSH","IT","GDDY","CDW","JNPR","ANET","STX","WDC","ANSS","PTC",
    "VRSN","ZBRA","SMCI","PSTG","NTNX","KEYS","FFIV","AKAM","GLW","TRMB",
    "GOOGL","GOOG","META","NFLX","DIS","CMCSA","T","VZ","TMUS","CHTR",
    "PARA","WBD","OMC","IPG","NYT","FOXA","LYV","EA","TTWO","MTCH",
    "IAC","SNAP","PINS","SPOT","ZM","RBLX","DKNG",
    "AMZN","TSLA","MCD","NKE","SBUX","HD","LOW","TJX","BKNG","CMG",
    "ORLY","ROST","AZO","APTV","GM","F","TSCO","YUM","DHI","LEN",
    "PHM","NVR","TOL","KMX","AN","ULTA","RL","PVH","HAS","MAT",
    "WHR","CCL","RCL","NCLH","MGM","WYNN","LVS","MAR","HLT","H",
    "EXPE","ABNB","EBAY","ETSY","BBY","DPZ","DECK","ONON","LULU",
    "CELH","ELF","CAVA","WING","SHAK","TXRH","CVNA","CARG","VRM",
    "NIO","LI","XPEV","RIVN","LCID","NKLA","BLNK","CHPT",
    "WMT","COST","PG","KO","PEP","MDLZ","PM","MO","CL","KMB",
    "EL","CHD","CLX","GIS","K","HSY","MKC","STZ","MNST","KDP",
    "WBA","CVS","MCK","CAH","COTY","SJM","CAG","CPB","HRL",
    "LLY","JNJ","ABBV","MRK","PFE","AMGN","GILD","REGN","VRTX","BMY",
    "BIIB","ILMN","EW","ZBH","BAX","BDX","BSX","SYK","MDT","ABT",
    "TMO","DHR","A","IDXX","ALGN","ISRG","DXCM","PODD","INCY","MRNA",
    "BNTX","ALNY","IONS","SRPT","RARE","EXAS","ACAD","LNTH","TMDX","RXRX",
    "NUVL","ROIV","HIMS","TDOC","DOCS","NTRA","CRSP","NTLA","EDIT","BEAM","PACB",
    "JPM","BAC","WFC","GS","MS","C","BLK","SCHW","AXP","COF",
    "DFS","SYF","ALLY","USB","PNC","TFC","MTB","CFG","FITB","KEY",
    "ICE","CME","NDAQ","CBOE","MSCI","MCO","SPGI","FDS","BR","FIS",
    "FISV","FLT","GPN","WEX","JKHY","FICO","V","MA","PYPL","SQ",
    "AFRM","UPST","SOFI","HOOD","LC","COIN","MSTR","MARA","RIOT","CLSK",
    "HUT","WULF","CIFR","CORZ","BX","KKR","APO","ARES","CG","BAM",
    "GE","GEV","HON","MMM","UPS","FDX","BA","LMT","RTX","NOC",
    "GD","LHX","TDY","HII","LDOS","SAIC","BAH","CACI","KTOS","AXON",
    "CAT","DE","PCAR","CMI","EMR","ROK","ITW","DOV","PH","AME",
    "XYL","ROP","HUBB","ETN","CARR","OTIS","TT","JCI","GNRC","PWR",
    "BLDR","IBP","TREX","AZEK","CSX","UNP","NSC","XPO","ODFL","SAIA",
    "URI","RSG","WM","CTAS","VRSK","EFX","TRU","MSI","JBHT","CHRW",
    "XOM","CVX","COP","EOG","OXY","SLB","HAL","DVN","MPC","PSX",
    "VLO","HES","APA","CTRA","BKR","LNG",
    "VST","CEG","NRG","AES","NEE","EXC","PCG","ETR","CNP","AEP",
    "FSLR","RUN","ARRY","BE","PLUG","BLDP","ENPH","VRT",
    "LIN","APD","SHW","PPG","ECL","IFF","ALB","FCX","NEM","NUE",
    "STLD","VMC","MLM","MOS","CF","AVY",
    "AMT","PLD","EQIX","CCI","DLR","WELL","VTR","ARE","SPG","O",
    "PSA","EXR","INVH","MAA","AVB","EQR","ESS","CPT","NNN",
    "PLTR","CRWD","PANW","NET","OKTA","ZS","CYBR","S","DDOG","SNOW",
    "MDB","GTLB","HUBS","VEEV","TEAM","MNDY","BRZE","CFLT","DOCN",
    "APPN","PCTY","PAYC","WDAY","ADBE","ESTC","DT","BOX","DOCU",
    "APP","TTD","MGNI","PUBM","CSGP",
    "SHOP","MELI","SE","CPNG","GRAB","GLBE","PDD","BABA","JD",
    "RKLB","ASTS","LUNR","SPCE","IRDM","PL",
    "IONQ","RGTI","QUBT","QBTS","ARQQ",
    "SOUN","BBAI","AI","AMBA",
    "DASH","UBER","LYFT","CART","OLO","TOST","PAR",
    "DUOL","UDMY","COUR","CHEGG","LOPE",
    "FOUR","DLO","PAGS","FLYW",
    "CPRT","LAD","PAG","ABG",
]

SECTOR_MAP = {
    "AAPL":"Technology","MSFT":"Technology","NVDA":"Semiconductors","AVGO":"Semiconductors",
    "ORCL":"Software","CRM":"Software","ACN":"Technology","IBM":"Technology",
    "TXN":"Semiconductors","QCOM":"Semiconductors","AMD":"Semiconductors","NOW":"Software",
    "INTU":"Software","AMAT":"Semiconductors","ADI":"Semiconductors","MU":"Semiconductors",
    "LRCX":"Semiconductors","KLAC":"Semiconductors","SNPS":"Software","CDNS":"Software",
    "MCHP":"Semiconductors","NXPI":"Semiconductors","ON":"Semiconductors","SMCI":"Technology",
    "PSTG":"Technology","GOOGL":"Communication","GOOG":"Communication","META":"Communication",
    "NFLX":"Communication","DIS":"Communication","CMCSA":"Communication","TMUS":"Communication",
    "EA":"Communication","TTWO":"Communication","SNAP":"Communication","PINS":"Communication",
    "SPOT":"Communication","ZM":"Communication","RBLX":"Communication","DKNG":"Communication",
    "AMZN":"Consumer Disc","TSLA":"EV","MCD":"Consumer Disc","NKE":"Consumer Disc",
    "SBUX":"Consumer Disc","HD":"Consumer Disc","LOW":"Consumer Disc","TJX":"Consumer Disc",
    "BKNG":"Consumer Disc","CMG":"Consumer Disc","ORLY":"Consumer Disc","ROST":"Consumer Disc",
    "AZO":"Consumer Disc","ULTA":"Consumer Disc","CCL":"Consumer Disc","RCL":"Consumer Disc",
    "MAR":"Consumer Disc","HLT":"Consumer Disc","ABNB":"Consumer Disc","EBAY":"Consumer Disc",
    "ETSY":"Consumer Disc","DECK":"Consumer Disc","ONON":"Consumer Disc","LULU":"Consumer Disc",
    "CELH":"Consumer Disc","ELF":"Consumer Disc","CAVA":"Consumer Disc","WING":"Consumer Disc",
    "CVNA":"Consumer Disc","NIO":"EV","RIVN":"EV","LCID":"EV","XPEV":"EV",
    "WMT":"Consumer Staples","COST":"Consumer Staples","PG":"Consumer Staples",
    "KO":"Consumer Staples","PEP":"Consumer Staples","MO":"Consumer Staples",
    "MNST":"Consumer Staples","CVS":"Consumer Staples","MCK":"Consumer Staples",
    "LLY":"Pharma","JNJ":"Healthcare","ABBV":"Pharma","MRK":"Pharma","PFE":"Pharma",
    "AMGN":"Biotech","GILD":"Biotech","REGN":"Biotech","VRTX":"Biotech","BMY":"Pharma",
    "BIIB":"Biotech","ISRG":"Healthcare","MDT":"Healthcare","ABT":"Healthcare",
    "TMO":"Healthcare","DHR":"Healthcare","MRNA":"Biotech","BNTX":"Biotech",
    "ALNY":"Biotech","SRPT":"Biotech","LNTH":"Biotech","TMDX":"Healthcare",
    "HIMS":"Health Tech","TDOC":"Health Tech","DOCS":"Health Tech","CRSP":"Biotech",
    "JPM":"Finance","BAC":"Finance","WFC":"Finance","GS":"Finance","MS":"Finance",
    "C":"Finance","BLK":"Finance","SCHW":"Finance","AXP":"Finance","COF":"Finance",
    "ICE":"Finance","CME":"Finance","MSCI":"Finance","MCO":"Finance","SPGI":"Finance",
    "FICO":"Fintech","V":"Fintech","MA":"Fintech","PYPL":"Fintech","SQ":"Fintech",
    "AFRM":"Fintech","UPST":"Fintech","SOFI":"Fintech","HOOD":"Fintech",
    "COIN":"Crypto","MSTR":"Crypto","MARA":"Crypto","RIOT":"Crypto","CLSK":"Crypto",
    "HUT":"Crypto","WULF":"Crypto","BX":"Finance","KKR":"Finance","APO":"Finance",
    "GE":"Industrials","GEV":"Industrials","HON":"Industrials","BA":"Aerospace",
    "LMT":"Defense","RTX":"Defense","NOC":"Defense","GD":"Defense","LHX":"Defense",
    "LDOS":"Defense","SAIC":"Defense","BAH":"Defense","CACI":"Defense","KTOS":"Defense",
    "AXON":"Defense Tech","CAT":"Industrials","DE":"Industrials","ETN":"Industrials",
    "PWR":"Industrials","BLDR":"Industrials","CSX":"Industrials","UNP":"Industrials",
    "XOM":"Energy","CVX":"Energy","COP":"Energy","EOG":"Energy","OXY":"Energy",
    "SLB":"Energy","HAL":"Energy","LNG":"Energy",
    "VST":"Power","CEG":"Nuclear","NRG":"Power","NEE":"Utilities","EXC":"Utilities",
    "FSLR":"Solar","ENPH":"Solar","BE":"Clean Energy","PLUG":"Clean Energy","VRT":"Power Infra",
    "AMT":"Real Estate","PLD":"Real Estate","EQIX":"Real Estate","CCI":"Real Estate",
    "PLTR":"Software","CRWD":"Cybersecurity","PANW":"Cybersecurity","NET":"Cybersecurity",
    "OKTA":"Cybersecurity","ZS":"Cybersecurity","DDOG":"Software","SNOW":"Software",
    "MDB":"Software","GTLB":"Software","HUBS":"Software","VEEV":"Software","TEAM":"Software",
    "MNDY":"Software","WDAY":"Software","ADBE":"Software","APP":"Ad Tech","TTD":"Ad Tech",
    "SHOP":"E-Commerce","MELI":"E-Commerce","SE":"E-Commerce","CPNG":"E-Commerce",
    "PDD":"E-Commerce","BABA":"E-Commerce","JD":"E-Commerce",
    "RKLB":"Space","ASTS":"Space","LUNR":"Space","SPCE":"Space",
    "IONQ":"Quantum","RGTI":"Quantum","QUBT":"Quantum","ARQQ":"Quantum",
    "SOUN":"AI","BBAI":"AI","AI":"AI",
    "DASH":"Consumer Disc","UBER":"Consumer Disc","LYFT":"Consumer Disc",
    "DUOL":"EdTech","UDMY":"EdTech","COUR":"EdTech","CHEGG":"EdTech",
}

COMPANY_MAP = {
    "AAPL":"Apple","MSFT":"Microsoft","NVDA":"Nvidia","AVGO":"Broadcom","ORCL":"Oracle",
    "CRM":"Salesforce","ACN":"Accenture","IBM":"IBM","TXN":"Texas Instruments","QCOM":"Qualcomm",
    "AMD":"AMD","NOW":"ServiceNow","INTU":"Intuit","AMAT":"Applied Materials","MU":"Micron",
    "LRCX":"Lam Research","KLAC":"KLA Corp","SNPS":"Synopsys","CDNS":"Cadence","SMCI":"Super Micro",
    "GOOGL":"Alphabet","GOOG":"Alphabet","META":"Meta","NFLX":"Netflix","DIS":"Disney",
    "CMCSA":"Comcast","TMUS":"T-Mobile","EA":"Electronic Arts","SNAP":"Snapchat",
    "PINS":"Pinterest","SPOT":"Spotify","RBLX":"Roblox","DKNG":"DraftKings",
    "AMZN":"Amazon","TSLA":"Tesla","MCD":"McDonald's","NKE":"Nike","SBUX":"Starbucks",
    "HD":"Home Depot","LOW":"Lowe's","TJX":"TJX","BKNG":"Booking Holdings","CMG":"Chipotle",
    "ORLY":"O'Reilly Auto","ROST":"Ross Stores","AZO":"AutoZone","ULTA":"Ulta Beauty",
    "CCL":"Carnival","RCL":"Royal Caribbean","MAR":"Marriott","HLT":"Hilton",
    "ABNB":"Airbnb","EBAY":"eBay","ETSY":"Etsy","DECK":"Deckers (HOKA/UGG)",
    "ONON":"On Running","LULU":"Lululemon","CELH":"Celsius Holdings","ELF":"e.l.f. Beauty",
    "CAVA":"Cava Group","WING":"Wingstop","CVNA":"Carvana","NIO":"NIO",
    "RIVN":"Rivian","LCID":"Lucid Motors",
    "WMT":"Walmart","COST":"Costco","PG":"Procter & Gamble","KO":"Coca-Cola",
    "PEP":"PepsiCo","MNST":"Monster Beverage","CVS":"CVS Health","MCK":"McKesson",
    "LLY":"Eli Lilly","JNJ":"Johnson & Johnson","ABBV":"AbbVie","MRK":"Merck","PFE":"Pfizer",
    "AMGN":"Amgen","GILD":"Gilead","REGN":"Regeneron","VRTX":"Vertex","BMY":"Bristol Myers",
    "ISRG":"Intuitive Surgical","MDT":"Medtronic","ABT":"Abbott","TMO":"Thermo Fisher",
    "DHR":"Danaher","MRNA":"Moderna","BNTX":"BioNTech","ALNY":"Alnylam","SRPT":"Sarepta",
    "LNTH":"Lantheus","TMDX":"TransMedics","HIMS":"Hims & Hers","TDOC":"Teladoc",
    "DOCS":"Doximity","CRSP":"CRISPR Therapeutics",
    "JPM":"JPMorgan","BAC":"Bank of America","WFC":"Wells Fargo","GS":"Goldman Sachs",
    "MS":"Morgan Stanley","C":"Citigroup","BLK":"BlackRock","SCHW":"Charles Schwab",
    "AXP":"American Express","COF":"Capital One","ICE":"Intercontinental Exchange",
    "CME":"CME Group","MSCI":"MSCI","MCO":"Moody's","SPGI":"S&P Global",
    "FICO":"Fair Isaac","V":"Visa","MA":"Mastercard","PYPL":"PayPal","SQ":"Block",
    "AFRM":"Affirm","UPST":"Upstart","SOFI":"SoFi","HOOD":"Robinhood",
    "COIN":"Coinbase","MSTR":"MicroStrategy","MARA":"Marathon Digital","RIOT":"Riot Platforms",
    "BX":"Blackstone","KKR":"KKR","APO":"Apollo Global",
    "GE":"GE Aerospace","GEV":"GE Vernova","HON":"Honeywell","BA":"Boeing",
    "LMT":"Lockheed Martin","RTX":"RTX Corp","NOC":"Northrop Grumman","GD":"General Dynamics",
    "LHX":"L3Harris","LDOS":"Leidos","SAIC":"SAIC","BAH":"Booz Allen","KTOS":"Kratos Defense",
    "AXON":"Axon Enterprise","CAT":"Caterpillar","DE":"John Deere","ETN":"Eaton",
    "PWR":"Quanta Services","BLDR":"Builders FirstSource",
    "XOM":"ExxonMobil","CVX":"Chevron","COP":"ConocoPhillips","EOG":"EOG Resources",
    "OXY":"Occidental","SLB":"SLB","HAL":"Halliburton","LNG":"Cheniere Energy",
    "VST":"Vistra Energy","CEG":"Constellation Energy","NEE":"NextEra Energy",
    "FSLR":"First Solar","ENPH":"Enphase","BE":"Bloom Energy","PLUG":"Plug Power","VRT":"Vertiv",
    "PLTR":"Palantir","CRWD":"CrowdStrike","PANW":"Palo Alto Networks","NET":"Cloudflare",
    "OKTA":"Okta","ZS":"Zscaler","DDOG":"Datadog","SNOW":"Snowflake","MDB":"MongoDB",
    "GTLB":"GitLab","HUBS":"HubSpot","VEEV":"Veeva","TEAM":"Atlassian","MNDY":"Monday.com",
    "WDAY":"Workday","ADBE":"Adobe","APP":"AppLovin","TTD":"The Trade Desk",
    "SHOP":"Shopify","MELI":"MercadoLibre","SE":"Sea Limited","CPNG":"Coupang",
    "PDD":"PDD Holdings","BABA":"Alibaba","JD":"JD.com",
    "RKLB":"Rocket Lab","ASTS":"AST SpaceMobile","LUNR":"Intuitive Machines","SPCE":"Virgin Galactic",
    "IONQ":"IonQ","RGTI":"Rigetti","QUBT":"Quantum Computing","ARQQ":"Arqit Quantum",
    "SOUN":"SoundHound AI","BBAI":"BigBear.ai","AI":"C3.ai",
    "DASH":"DoorDash","UBER":"Uber","LYFT":"Lyft",
    "DUOL":"Duolingo","UDMY":"Udemy","COUR":"Coursera","CHEGG":"Chegg",
}

# Company website URLs (hardcoded for known tickers)
WEBSITE_MAP = {
    "AAPL":"https://www.apple.com","MSFT":"https://www.microsoft.com","NVDA":"https://www.nvidia.com",
    "AVGO":"https://www.broadcom.com","ORCL":"https://www.oracle.com","CRM":"https://www.salesforce.com",
    "GOOGL":"https://www.google.com","GOOG":"https://www.google.com","META":"https://www.meta.com",
    "AMZN":"https://www.amazon.com","TSLA":"https://www.tesla.com","NFLX":"https://www.netflix.com",
    "AMD":"https://www.amd.com","INTC":"https://www.intel.com","QCOM":"https://www.qualcomm.com",
    "TXN":"https://www.ti.com","AMAT":"https://www.appliedmaterials.com","MU":"https://www.micron.com",
    "LRCX":"https://www.lamresearch.com","KLAC":"https://www.kla.com","SNPS":"https://www.synopsys.com",
    "CDNS":"https://www.cadence.com","NOW":"https://www.servicenow.com","INTU":"https://www.intuit.com",
    "ADBE":"https://www.adobe.com","WDAY":"https://www.workday.com","TEAM":"https://www.atlassian.com",
    "HUBS":"https://www.hubspot.com","VEEV":"https://www.veeva.com","MDB":"https://www.mongodb.com",
    "DDOG":"https://www.datadoghq.com","SNOW":"https://www.snowflake.com","NET":"https://www.cloudflare.com",
    "CRWD":"https://www.crowdstrike.com","PANW":"https://www.paloaltonetworks.com","ZS":"https://www.zscaler.com",
    "OKTA":"https://www.okta.com","PLTR":"https://www.palantir.com","SHOP":"https://www.shopify.com",
    "MELI":"https://www.mercadolibre.com","SE":"https://www.seagroup.com","BABA":"https://www.alibaba.com",
    "JD":"https://www.jd.com","PDD":"https://www.pddholdings.com","CPNG":"https://www.coupang.com",
    "UBER":"https://www.uber.com","LYFT":"https://www.lyft.com","DASH":"https://www.doordash.com",
    "ABNB":"https://www.airbnb.com","BKNG":"https://www.bookingholdings.com","EXPE":"https://www.expedia.com",
    "COIN":"https://www.coinbase.com","HOOD":"https://www.robinhood.com","SOFI":"https://www.sofi.com",
    "AFRM":"https://www.affirm.com","UPST":"https://www.upstart.com","SQ":"https://www.block.xyz",
    "PYPL":"https://www.paypal.com","V":"https://www.visa.com","MA":"https://www.mastercard.com",
    "JPM":"https://www.jpmorganchase.com","BAC":"https://www.bankofamerica.com","WFC":"https://www.wellsfargo.com",
    "GS":"https://www.goldmansachs.com","MS":"https://www.morganstanley.com","BLK":"https://www.blackrock.com",
    "SCHW":"https://www.schwab.com","AXP":"https://www.americanexpress.com","BX":"https://www.blackstone.com",
    "KKR":"https://www.kkr.com","APO":"https://www.apollo.com","ARES":"https://www.aresmgmt.com",
    "LLY":"https://www.lilly.com","JNJ":"https://www.jnj.com","ABBV":"https://www.abbvie.com",
    "MRK":"https://www.merck.com","PFE":"https://www.pfizer.com","AMGN":"https://www.amgen.com",
    "GILD":"https://www.gilead.com","REGN":"https://www.regeneron.com","VRTX":"https://www.vrtx.com",
    "MRNA":"https://www.modernatx.com","ISRG":"https://www.intuitive.com","TMO":"https://www.thermofisher.com",
    "DHR":"https://www.danaher.com","DXCM":"https://www.dexcom.com","HIMS":"https://www.forhims.com",
    "LMT":"https://www.lockheedmartin.com","RTX":"https://www.rtx.com","NOC":"https://www.northropgrumman.com",
    "GD":"https://www.gd.com","BA":"https://www.boeing.com","AXON":"https://www.axon.com",
    "CAT":"https://www.caterpillar.com","DE":"https://www.deere.com","HON":"https://www.honeywell.com",
    "ETN":"https://www.eaton.com","GE":"https://www.ge.com","UPS":"https://www.ups.com",
    "FDX":"https://www.fedex.com","XOM":"https://www.exxonmobil.com","CVX":"https://www.chevron.com",
    "NEE":"https://www.nexteraenergy.com","FSLR":"https://www.firstsolar.com","ENPH":"https://www.enphase.com",
    "VRT":"https://www.vertiv.com","VST":"https://www.vistracorp.com","CEG":"https://www.constellationenergy.com",
    "WMT":"https://www.walmart.com","COST":"https://www.costco.com","AMZN":"https://www.amazon.com",
    "NKE":"https://www.nike.com","SBUX":"https://www.starbucks.com","MCD":"https://www.mcdonalds.com",
    "TSLA":"https://www.tesla.com","RBLX":"https://www.roblox.com","SPOT":"https://www.spotify.com",
    "DUOL":"https://www.duolingo.com","CELH":"https://www.celsius.com","ELF":"https://www.elfcosmetics.com",
    "ONON":"https://www.on-running.com","LULU":"https://www.lululemon.com","CAVA":"https://cava.com",
    "WING":"https://www.wingstop.com","CVNA":"https://www.carvana.com","APP":"https://www.applovin.com",
    "TTD":"https://www.thetradedesk.com","RKLB":"https://www.rocketlabusa.com","ASTS":"https://ast-science.com",
    "IONQ":"https://ionq.com","SOUN":"https://www.soundhound.com","MSTR":"https://www.microstrategy.com",
    "TSLA":"https://www.tesla.com","NIO":"https://www.nio.com","RIVN":"https://www.rivian.com",
    "LCID":"https://www.lucidmotors.com",
}

# Investor Relations URLs
IR_MAP = {
    "AAPL":"https://investor.apple.com","MSFT":"https://www.microsoft.com/en-us/investor",
    "NVDA":"https://investor.nvidia.com","AVGO":"https://investors.broadcom.com",
    "ORCL":"https://investor.oracle.com","CRM":"https://investor.salesforce.com",
    "GOOGL":"https://abc.xyz/investor","GOOG":"https://abc.xyz/investor",
    "META":"https://investor.fb.com","AMZN":"https://ir.aboutamazon.com",
    "TSLA":"https://ir.tesla.com","NFLX":"https://ir.netflix.net",
    "AMD":"https://ir.amd.com","QCOM":"https://investor.qualcomm.com",
    "AMAT":"https://investor.appliedmaterials.com","MU":"https://investors.micron.com",
    "NOW":"https://investors.servicenow.com","INTU":"https://investors.intuit.com",
    "ADBE":"https://www.adobe.com/investor-relations.html",
    "WDAY":"https://investor.workday.com","TEAM":"https://investors.atlassian.com",
    "DDOG":"https://investors.datadoghq.com","SNOW":"https://investors.snowflake.com",
    "NET":"https://investors.cloudflare.com","CRWD":"https://ir.crowdstrike.com",
    "PANW":"https://investors.paloaltonetworks.com","PLTR":"https://investors.palantir.com",
    "SHOP":"https://investors.shopify.com","MELI":"https://investor.mercadolibre.com",
    "COIN":"https://investor.coinbase.com","HOOD":"https://investors.robinhood.com",
    "UBER":"https://investor.uber.com","DASH":"https://ir.doordash.com",
    "ABNB":"https://investors.airbnb.com","V":"https://investor.visa.com",
    "MA":"https://investor.mastercard.com","JPM":"https://www.jpmorganchase.com/ir",
    "BAC":"https://investor.bankofamerica.com","GS":"https://www.goldmansachs.com/investor-relations",
    "BLK":"https://ir.blackrock.com","BX":"https://ir.blackstone.com",
    "LLY":"https://investor.lilly.com","JNJ":"https://investor.jnj.com",
    "ABBV":"https://investors.abbvie.com","MRK":"https://www.merck.com/investor-relations",
    "PFE":"https://investors.pfizer.com","AMGN":"https://investors.amgen.com",
    "MRNA":"https://investors.modernatx.com","ISRG":"https://isrg.com/investor-relations",
    "LMT":"https://www.lockheedmartin.com/en-us/who-we-are/investor-relations.html",
    "RTX":"https://investors.rtx.com","BA":"https://investors.boeing.com",
    "AXON":"https://investor.axon.com","CAT":"https://investors.caterpillar.com",
    "XOM":"https://investor.exxonmobil.com","CVX":"https://www.chevron.com/investors",
    "NEE":"https://www.nexteraenergy.com/investors.html","FSLR":"https://investor.firstsolar.com",
    "ENPH":"https://investor.enphase.com","VRT":"https://investors.vertiv.com",
    "WMT":"https://stock.walmart.com","COST":"https://investor.costco.com",
    "NKE":"https://investors.nike.com","MCD":"https://corporate.mcdonalds.com/corpmcd/investors.html",
    "DUOL":"https://investors.duolingo.com","CELH":"https://ir.celsius.com",
    "CAVA":"https://investors.cava.com","APP":"https://investors.applovin.com",
    "TTD":"https://investors.thetradedesk.com","RKLB":"https://www.rocketlabusa.com/investors",
    "IONQ":"https://ionq.com/investors","MSTR":"https://www.microstrategy.com/en/investor-relations",
    "RIVN":"https://rivian.com/investors","LCID":"https://ir.lucidmotors.com",
    "CVNA":"https://investors.carvana.com","SHOP":"https://investors.shopify.com",
    "PLTR":"https://investors.palantir.com",
}

# Deduplicate
seen = set()
CLEAN = []
for t in TICKERS:
    t = t.strip()
    if t and t not in seen and t.replace('.','').isalpha() and len(t) <= 5:
        seen.add(t)
        CLEAN.append(t)
TICKERS = CLEAN

print(f"📈 Stock Screener — {len(TICKERS)} tickers")
print(f"Period: {START} → {END}")

# Load progress
results = []
start_idx = 0
if os.path.exists(PROGRESS_FILE):
    try:
        with open(PROGRESS_FILE) as f:
            progress = json.load(f)
        results = progress.get("results", [])
        start_idx = progress.get("next_idx", 0)
        if start_idx < len(TICKERS):
            print(f"Resuming from {start_idx}/{len(TICKERS)} ({len(results)} done)\n")
        else:
            print(f"Already complete — regenerating HTML.\n")
            start_idx = len(TICKERS)
    except:
        pass
else:
    print("Pulling data from 2000 — saves every 100 tickers, safe to Ctrl+C and resume.\n")

for i in range(start_idx, len(TICKERS)):
    ticker = TICKERS[i]
    try:
        data = yf.download(ticker, start=START, end=END, interval="1mo", progress=False, auto_adjust=True)
        if data.empty or len(data) < 6:
            continue
        if isinstance(data.columns, pd.MultiIndex):
            closes = data["Close"][ticker].dropna()
        else:
            closes = data["Close"].dropna()
        if len(closes) < 6:
            continue

        prices = [round(float(p), 2) for p in closes.tolist()]
        dates = [d.strftime("%Y-%m") for d in closes.index.tolist()]
        entry = prices[0]
        current = prices[-1]
        peak = max(prices)
        peak_idx = prices.index(peak)
        entry_year = closes.index[0].to_pydatetime().year
        peak_year = closes.index[peak_idx].to_pydatetime().year
        if entry <= 0:
            continue

        peak_multiple = round(peak / entry, 2)
        current_multiple = round(current / entry, 2)
        years_to_peak = round(peak_idx / 12, 1) if peak_idx > 0 else 0.1
        annual_to_peak = round(((peak / entry) ** (1 / max(years_to_peak, 0.1)) - 1) * 100, 0)

        results.append({
            "ticker": ticker,
            "company": COMPANY_MAP.get(ticker, ticker),
            "sector": SECTOR_MAP.get(ticker, "Other"),
            "website": WEBSITE_MAP.get(ticker, ""),
            "ir": IR_MAP.get(ticker, ""),
            "dataStart": dates[0][:4],
            "entryPrice": round(entry, 2),
            "entryYear": entry_year,
            "peak": round(peak, 2),
            "peakYear": peak_year,
            "peakIdx": peak_idx,
            "current": round(current, 2),
            "peakMultiple": peak_multiple,
            "currentMultiple": current_multiple,
            "pctOffPeak": round(((current - peak) / peak) * 100, 1),
            "pctRetainedOfPeak": round((current / peak) * 100, 1),
            "yearsToPeak": years_to_peak,
            "annualToPeak": int(annual_to_peak),
            "prices": prices,
            "dates": dates,
        })

        if current_multiple >= 5 or i % 100 == 0:
            print(f"[{i+1}/{len(TICKERS)}] {ticker}: {current_multiple}x now, {peak_multiple}x peak")

    except Exception as e:
        pass

    if i % 100 == 0:
        with open(PROGRESS_FILE, "w") as f:
            json.dump({"results": results, "next_idx": i + 1}, f)

with open(PROGRESS_FILE, "w") as f:
    json.dump({"results": results, "next_idx": len(TICKERS)}, f)

print(f"\nDone — {len(results)} stocks. Generating HTML...\n")

results_sorted = sorted(results, key=lambda x: x["currentMultiple"], reverse=True)
DATA_JSON = json.dumps(results_sorted)
GENERATED = datetime.today().strftime("%b %d, %Y")
COUNT = str(len(results_sorted))

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Stock Screener</title>
<style>
* { box-sizing: border-box; margin: 0; padding: 0; }
body { background: #0f0f13; color: #e2e8f0; font-family: system-ui, sans-serif; padding: 16px; }
select { background: #2d2d3f; color: #f1f5f9; border: 1px solid #3f3f5a; border-radius: 8px; padding: 8px 12px; font-size: 13px; width: 100%; }
input[type=range] { width: 100%; accent-color: #6366f1; }
</style>
</head>
<body>
<div id="root"></div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/react/18.2.0/umd/react.production.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/react-dom/18.2.0/umd/react-dom.production.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/babel-standalone/7.23.2/babel.min.js"></script>
<script>
window.__DATA__ = DATA_JSON_PLACEHOLDER;
window.__META__ = { count: COUNT_PLACEHOLDER, generated: "GENERATED_PLACEHOLDER", end: "END_PLACEHOLDER" };
</script>
<script type="text/babel">
const { useState, useMemo } = React;
const ALL_DATA = window.__DATA__;
const { count, generated, end } = window.__META__;

const retainColor = p => p>=90?"#22c55e":p>=70?"#84cc16":p>=50?"#eab308":"#ef4444";
const xColor = x => x>=50?"#c084fc":x>=20?"#60a5fa":x>=10?"#34d399":"#94a3b8";
const fmtMoney = n => Math.round(n).toLocaleString("en-US");

const SORT_OPTIONS = [
  {col:"currentMultiple", label:"Biggest gain"},
  {col:"peakMultiple",    label:"Best ever"},
  {col:"pctRetainedOfPeak", label:"Most stable"},
  {col:"pctOffPeak",     label:"Biggest drop"},
];

// Recalculate stats for a given start year from the stored price/date arrays
function calcFromYear(d, startYear) {
  const idx = d.dates.findIndex(dt => parseInt(dt.slice(0,4)) >= startYear);
  if (idx === -1) return null;
  const prices = d.prices.slice(idx);
  const dates = d.dates.slice(idx);
  if (prices.length < 3) return null;
  const entry = prices[0];
  const current = prices[prices.length - 1];
  const peak = Math.max(...prices);
  const peakIdx = prices.indexOf(peak);
  const peakYear = parseInt(dates[peakIdx].slice(0,4));
  const entryYear = parseInt(dates[0].slice(0,4));
  if (entry <= 0) return null;
  const peakMultiple = Math.round(peak / entry * 100) / 100;
  const currentMultiple = Math.round(current / entry * 100) / 100;
  const pctRetainedOfPeak = Math.round(current / peak * 1000) / 10;
  const pctOffPeak = Math.round((current - peak) / peak * 1000) / 10;
  // yearsToPeak: minimum 1 year to avoid absurd annualized numbers for short windows
  const yearsToPeak = Math.max(Math.round(peakIdx / 12 * 10) / 10, 1);
  // cap annualized at 999% so recent IPOs don't show insane numbers
  const annualToPeak = Math.min(Math.round((Math.pow(peak / entry, 1 / yearsToPeak) - 1) * 100), 999);
  return {
    ...d,
    entry, current, peak, peakIdx, peakYear, entryYear,
    peakMultiple, currentMultiple, pctRetainedOfPeak, pctOffPeak,
    yearsToPeak, annualToPeak,
    prices, dates,  // sliced to startYear — chart matches numbers
  };
}

function Sparkline({ prices, peakIdx, dates }) {
  const W = 600, H = 120, PAD = 8;
  const min = Math.min(...prices);
  const max = Math.max(...prices);
  const range = max - min || 1;
  const n = prices.length;
  const x = i => PAD + (i / (n - 1)) * (W - PAD * 2);
  const y = v => PAD + (1 - (v - min) / range) * (H - PAD * 2);
  const pts = prices.map((p, i) => x(i) + "," + y(p)).join(" ");
  const fill = x(0) + "," + H + " " + pts + " " + x(n-1) + "," + H;
  const labels = [];
  dates.forEach((d, i) => { if (d.endsWith("-01")) labels.push({ x: x(i), year: d.slice(0,4) }); });
  return (
    <svg viewBox={"0 0 " + W + " " + (H + 20)} style={{width:"100%",display:"block",marginTop:12}}>
      <defs>
        <linearGradient id="g" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#6366f1" stopOpacity="0.3"/>
          <stop offset="100%" stopColor="#6366f1" stopOpacity="0"/>
        </linearGradient>
      </defs>
      <polygon points={fill} fill="url(#g)"/>
      <polyline points={pts} fill="none" stroke="#6366f1" strokeWidth="1.5" strokeLinejoin="round"/>
      <circle cx={x(peakIdx)} cy={y(prices[peakIdx])} r="4" fill="#f59e0b"/>
      <text x={x(peakIdx)} y={y(prices[peakIdx]) - 8} textAnchor="middle" fontSize="9" fill="#f59e0b">peak</text>
      <circle cx={x(n-1)} cy={y(prices[n-1])} r="4" fill="#22c55e"/>
      {labels.map(l => <text key={l.year} x={l.x} y={H+16} textAnchor="middle" fontSize="9" fill="#475569">{l.year}</text>)}
    </svg>
  );
}

function LinkBtn({ href, label, fallback }) {
  const url = href || fallback;
  return (
    <a href={url} target="_blank" rel="noreferrer"
      onClick={e => e.stopPropagation()}
      style={{fontSize:11, color:"#94a3b8", background:"#16162a", padding:"3px 10px",
        borderRadius:6, textDecoration:"none", border:"1px solid #3f3f5a", whiteSpace:"nowrap"}}>
      {label} ↗
    </a>
  );
}

function App() {
  const [minX, setMinX] = useState(1);
  const [minRetained, setMinRetained] = useState(0);
  const [startYear, setStartYear] = useState(2019);
  const [sector, setSector] = useState("All");
  const [search, setSearch] = useState("");
  const [sortBy, setSortBy] = useState("currentMultiple");
  const [sortDir, setSortDir] = useState("desc");
  const [expanded, setExpanded] = useState(null);

  const handleSort = col => {
    setSortDir(prev => sortBy === col ? (prev === "desc" ? "asc" : "desc") : "desc");
    setSortBy(col);
  };

  const allSectors = ["All", ...Array.from(new Set(ALL_DATA.map(d => d.sector))).sort()];

  const computed = useMemo(() => {
    return ALL_DATA.map(d => calcFromYear(d, startYear)).filter(Boolean);
  }, [startYear]);

  const filtered = useMemo(() => {
    return [...computed]
      .filter(d => d.currentMultiple >= minX)
      .filter(d => d.pctRetainedOfPeak >= minRetained)
      .filter(d => sector === "All" || d.sector === sector)
      .filter(d => search === "" || d.ticker.includes(search.toUpperCase()) || (d.company||"").toUpperCase().includes(search.toUpperCase()))
      .sort((a, b) => sortDir === "desc" ? (b[sortBy]??0) - (a[sortBy]??0) : (a[sortBy]??0) - (b[sortBy]??0));
  }, [computed, minX, minRetained, sector, search, sortBy, sortDir]);

  return (
    <div style={{maxWidth:700, margin:"0 auto"}}>
      <div style={{marginBottom:18}}>
        <h1 style={{fontSize:20, fontWeight:800, color:"#f8fafc"}}>📈 Stock Screener</h1>
        <p style={{color:"#64748b", fontSize:12, marginTop:4}}>{count} stocks · Generated {generated}</p>
      </div>

      <div style={{background:"#1e1e2e", borderRadius:12, padding:16, marginBottom:14, display:"flex", flexDirection:"column", gap:14}}>

        <div>
          <div style={{display:"flex", justifyContent:"space-between", marginBottom:4}}>
            <label style={{fontSize:12, color:"#94a3b8"}}>Start Date</label>
            <strong style={{color:"#a5b4fc", fontSize:13}}>{startYear}</strong>
          </div>
          <input type="range" min={2000} max={2025} step={1} value={startYear} onChange={e => { setStartYear(+e.target.value); setExpanded(null); }}/>
          <div style={{display:"flex", justifyContent:"space-between", fontSize:10, color:"#475569", marginTop:2}}>
            <span>2000</span><span>2025</span>
          </div>
        </div>

        <div>
          <div style={{display:"flex", justifyContent:"space-between", marginBottom:4}}>
            <label style={{fontSize:12, color:"#94a3b8"}}>Growth ×</label>
            <strong style={{color:"#a5b4fc", fontSize:13}}>{minX}x or more</strong>
          </div>
          <input type="range" min={1} max={60} step={1} value={minX} onChange={e => setMinX(+e.target.value)}/>
        </div>

        <div>
          <div style={{display:"flex", justifyContent:"space-between", marginBottom:4}}>
            <label style={{fontSize:12, color:"#94a3b8"}}>Retention %</label>
            <strong style={{color:"#a5b4fc", fontSize:13}}>{minRetained}% of peak kept</strong>
          </div>
          <input type="range" min={0} max={100} step={10} value={minRetained} onChange={e => setMinRetained(+e.target.value)}/>
        </div>

        <select value={sector} onChange={e => setSector(e.target.value)}>
          {allSectors.map(s => <option key={s} value={s}>{s}</option>)}
        </select>

        <div style={{display:"flex", gap:8, alignItems:"center"}}>
          <input
            placeholder="Search ticker or company..."
            value={search}
            onChange={e => setSearch(e.target.value)}
            style={{background:"#2d2d3f", color:"#f1f5f9", border:"1px solid #3f3f5a", borderRadius:8, padding:"8px 12px", fontSize:13, flex:1}}
          />
          <div style={{background:"#6366f1", borderRadius:8, padding:"8px 14px", fontSize:13, fontWeight:700, whiteSpace:"nowrap"}}>{filtered.length} stocks</div>
        </div>
      </div>

      <div style={{display:"flex", gap:8, flexWrap:"wrap", marginBottom:12, alignItems:"center"}}>
        <span style={{fontSize:11, color:"#475569"}}>Sort:</span>
        {SORT_OPTIONS.map(({col, label}) => (
          <button key={col} onClick={() => handleSort(col)}
            style={{background: sortBy===col ? "#6366f1" : "#1e1e2e", color: sortBy===col ? "#fff" : "#94a3b8",
              border:"1px solid " + (sortBy===col ? "#6366f1" : "#2d2d4a"), borderRadius:20,
              padding:"5px 12px", fontSize:12, cursor:"pointer", fontWeight:600}}>
            {label} {sortBy===col ? (sortDir==="desc" ? "↓" : "↑") : ""}
          </button>
        ))}
      </div>

      <div style={{display:"flex", flexDirection:"column", gap:10}}>
        {filtered.map(d => {
          const nowVal = fmtMoney(d.currentMultiple * 1000);
          const peakVal = fmtMoney(d.peakMultiple * 1000);
          const isOpen = expanded === d.ticker;
          const wFallback = "https://www.google.com/search?q=" + d.ticker + "+" + encodeURIComponent(d.company || d.ticker);
          const irFallback = "https://www.google.com/search?q=" + d.ticker + "+investor+relations";
          return (
            <div key={d.ticker} onClick={() => setExpanded(p => p === d.ticker ? null : d.ticker)}
              style={{background:"#1e1e2e", borderRadius:12, padding:"14px 16px", cursor:"pointer",
                border:"1px solid " + (isOpen ? "#6366f1" : "transparent")}}>

              <div style={{display:"flex", justifyContent:"space-between", alignItems:"flex-start", flexWrap:"wrap", gap:6}}>
                <div>
                  <span style={{fontWeight:800, color:"#c4b5fd", fontSize:18}}>{d.ticker}</span>
                  {d.company && d.company !== d.ticker &&
                    <span style={{color:"#64748b", fontSize:12, marginLeft:8}}>{d.company}</span>}
                </div>
                <div style={{display:"flex", gap:6, alignItems:"center", flexWrap:"wrap"}}>
                  <span style={{fontSize:10, color:"#475569", background:"#16162a", padding:"3px 8px", borderRadius:6}}>{d.sector}</span>
                  <LinkBtn href={d.website} label="Website" fallback={wFallback}/>
                  <LinkBtn href={d.ir} label="Investors" fallback={irFallback}/>
                </div>
              </div>

              <div style={{marginTop:12, background:"#16162a", borderRadius:10, padding:"12px 16px"}}>
                <div style={{fontSize:10, color:"#475569", marginBottom:4, letterSpacing:"0.06em", textTransform:"uppercase"}}>
                  ${startYear} · $1,000 invested
                </div>
                <div style={{display:"flex", alignItems:"baseline", gap:8, flexWrap:"wrap"}}>
                  <span style={{fontSize:12, color:"#475569"}}>$1,000 →</span>
                  <span style={{fontSize:28, fontWeight:900, color:xColor(d.currentMultiple), letterSpacing:"-0.02em"}}>${nowVal}</span>
                  <span style={{fontSize:12, color:"#475569"}}>today</span>
                  <span style={{fontSize:12, color:"#64748b"}}>(peaked at <span style={{color:"#f59e0b", fontWeight:700}}>${peakVal}</span>)</span>
                </div>
              </div>

              <div style={{display:"grid", gridTemplateColumns:"repeat(3,1fr)", gap:8, marginTop:8}}>
                {[
                  {label:"Peak multiple", value: d.peakMultiple + "x", color:"#60a5fa"},
                  {label:"Still held",    value: d.pctRetainedOfPeak + "%", color:retainColor(d.pctRetainedOfPeak)},
                  {label:"Off peak",      value: d.pctOffPeak + "%", color:d.pctOffPeak < -30 ? "#f87171" : "#64748b"},
                ].map(({label, value, color}) => (
                  <div key={label} style={{background:"#16162a", borderRadius:8, padding:"8px 0", textAlign:"center"}}>
                    <div style={{fontSize:10, color:"#475569", marginBottom:2}}>{label}</div>
                    <div style={{fontSize:15, fontWeight:800, color}}>{value}</div>
                  </div>
                ))}
              </div>

              <div style={{marginTop:8, height:4, background:"#2d2d4a", borderRadius:2, overflow:"hidden"}}>
                <div style={{width: Math.min(d.pctRetainedOfPeak, 100) + "%", height:"100%", background:retainColor(d.pctRetainedOfPeak), borderRadius:2}}/>
              </div>

              {isOpen && (
                <div style={{marginTop:12, borderTop:"1px solid #2d2d4a", paddingTop:12}}>
                  <div style={{display:"flex", gap:20, flexWrap:"wrap", marginBottom:4}}>
                    {[
                      ["Entry",   d.entryYear + " @ $" + d.entry.toFixed(2)],
                      ["Peak",    "$" + d.peak.toFixed(2) + " (" + d.peakYear + ")"],
                      ["Current", "$" + d.current.toFixed(2)],
                      ["Annualized to peak", "+" + d.annualToPeak + "%/yr over " + d.yearsToPeak + "y"],
                    ].map(([k, v]) => (
                      <div key={k}>
                        <span style={{color:"#475569", fontSize:11}}>{k}: </span>
                        <span style={{color:"#e2e8f0", fontSize:12, fontWeight:600}}>{v}</span>
                      </div>
                    ))}
                  </div>
                  <Sparkline prices={d.prices} peakIdx={d.peakIdx} dates={d.dates}/>
                  <div style={{display:"flex", gap:16, marginTop:4}}>
                    <span style={{fontSize:10, color:"#f59e0b"}}>● peak</span>
                    <span style={{fontSize:10, color:"#22c55e"}}>● current</span>
                  </div>
                </div>
              )}
            </div>
          );
        })}
        {filtered.length === 0 && (
          <div style={{textAlign:"center", color:"#475569", padding:50, background:"#1e1e2e", borderRadius:12}}>
            No stocks match — try adjusting the filters
          </div>
        )}
      </div>
      <p style={{color:"#2d2d4a", fontSize:11, marginTop:16, textAlign:"center"}}>
        S&P 500 + growth stocks · Yahoo Finance · {new Date().toLocaleDateString()}
      </p>
    </div>
  );
}

ReactDOM.createRoot(document.getElementById('root')).render(<App/>);
</script>
</body>
</html>"""

html = HTML_TEMPLATE \
    .replace("DATA_JSON_PLACEHOLDER", DATA_JSON) \
    .replace("COUNT_PLACEHOLDER", COUNT) \
    .replace("GENERATED_PLACEHOLDER", GENERATED) \
    .replace("END_PLACEHOLDER", END)

with open(OUTPUT_FILE, "w") as f:
    f.write(html)

print(f"Saved to Desktop: stock-screener-results.html")
print("Open it in Chrome!")
