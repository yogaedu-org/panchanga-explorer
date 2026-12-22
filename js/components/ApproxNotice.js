// Plain warning shown whenever positions come from the fallback formulas
// (library not loaded, or a library call failed).
export function ApproxNotice(service, date) {
    const positions = [service.getSunLongitude(date), service.getMoonLongitude(date)];
    if (positions.every(p => p.source === 'astronomy-engine')) return '';

    return `
        <div id="approx-notice" role="alert" class="bg-red-100 border-b-2 border-red-500 text-red-800 text-sm font-semibold px-4 py-2 text-center">
            ⚠ Approximate values: the astronomy library is not available. Tithi and nakshatra times may be about an hour off.
        </div>
    `;
}
