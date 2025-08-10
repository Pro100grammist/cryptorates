async function fetchRates() {
    try {
        const res = await fetch('/rates');
        const data = await res.json();
        const container = document.getElementById('crypto-rates');
        container.innerHTML = ''; // Clear previous rates

        const logos = {
            'BTC': 'https://s2.coinmarketcap.com/static/img/coins/64x64/1.png',
            'ETH': 'https://s2.coinmarketcap.com/static/img/coins/64x64/1027.png',
            'XRP': 'https://s2.coinmarketcap.com/static/img/coins/64x64/52.png',
            'AVAX': 'https://s2.coinmarketcap.com/static/img/coins/64x64/5805.png',
            'BNB': 'https://s2.coinmarketcap.com/static/img/coins/64x64/2710.png',
            'ADA': 'https://s2.coinmarketcap.com/static/img/coins/64x64/2010.png',
            'SOL': 'https://s2.coinmarketcap.com/static/img/coins/64x64/5426.png',
            'DOT': 'https://s2.coinmarketcap.com/static/img/coins/64x64/6636.png',
            'DOGE': 'https://s2.coinmarketcap.com/static/img/coins/64x64/74.png',
            'LINK': 'https://s2.coinmarketcap.com/static/img/coins/64x64/1975.png',
            'MATIC': 'https://s2.coinmarketcap.com/static/img/coins/64x64/3890.png',
            'TRX': 'https://s2.coinmarketcap.com/static/img/coins/64x64/1958.png'
        }
        
        for (let symbol of Object.keys(logos)) {
            const card = document.createElement('div');
            card.className = 'crypto-card';
            card.innerHTML = `
                <img src="${logos[symbol]}" alt="${symbol} logo">
                <h2>${symbol}</h2>
                <ul>
                    <li><strong>Binance Strong:</strong> $${data.binance[symbol]?.toFixed(2) ?? "-"}</li>
                    <li><strong>Coinbase:</strong> $${data.coinbase[symbol]?.toFixed(2) ?? "-"}</li>
                    <li><strong>Kraken:</strong> $${data.kraken[symbol]?.toFixed(2) ?? "-"}</li>
                </ul>
            `;
            container.appendChild(card);
        }
    } catch (err) {
        document.getElementById('crypto-rates').innerHTML = '<p>Error fetching rates. Please try again later.</p>';
    }
}

fetchRates();
setInterval(fetchRates, 30000); // Refresh rates every 30 seconds
