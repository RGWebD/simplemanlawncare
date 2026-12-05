def svg(p,vb='0 0 24 24',sw=2): return f'<svg viewBox="{vb}" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'
I={
'phone':svg('<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>'),
'mail':svg('<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/>'),
'arrow':svg('<path d="M5 12h14M13 6l6 6-6 6"/>'),
'pin':svg('<path d="M12 22s-7-6.2-7-12a7 7 0 0 1 14 0c0 5.8-7 12-7 12z"/><circle cx="12" cy="10" r="2.5"/>'),
'fb':svg('<path d="M15 3h-2.5A4.5 4.5 0 0 0 8 7.5V10H5.5v3.5H8V22h3.5v-8.5H14l.5-3.5h-3V7.5a1 1 0 0 1 1-1H15z"/>'),
'clock':svg('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
'flag':svg('<path d="M4 22V4M4 4h13l-2 4 2 4H4"/>'),
'star':'<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2l3 6.6 7.2.7-5.4 4.8 1.6 7.1L12 17.6 5.6 21.2l1.6-7.1L1.8 9.3 9 8.6z"/></svg>',
'mower':svg('<path d="M3 15h13l2-4H8"/><circle cx="6" cy="18" r="2"/><circle cx="15" cy="18" r="2"/><path d="M8 11 4 3"/><path d="M2 3h4"/>'),
'trim':svg('<path d="M4 3l9 13"/><path d="M13 16a3 3 0 1 0 4 4"/><path d="M17 20l3 1M15 21l1 2M18 17l3-1"/><path d="M7 7h3"/>'),
'user':svg('<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>'),
'map':svg('<path d="M9 3 3 6v15l6-3 6 3 6-3V3l-6 3z"/><path d="M9 3v15M15 6v15"/>'),
'chat':svg('<path d="M21 12a8 8 0 0 1-11.6 7.1L3 21l1.9-6.4A8 8 0 1 1 21 12z"/>'),
'help':svg('<circle cx="12" cy="12" r="9"/><path d="M9.5 9a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6V14M12 17h.01"/>'),
'sun':svg('<circle cx="12" cy="14" r="4"/><path d="M2 18h20M12 4v3M4.9 7.9l2.1 2.1M19.1 7.9 17 10M2 14h2M20 14h2"/>'),
'shield':svg('<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>'),
}
