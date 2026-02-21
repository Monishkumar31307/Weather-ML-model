export const continents = [
  'Africa', 'Antarctica', 'Asia', 'Europe', 'North America', 'Oceania', 'South America'
];

export const countriesByContinent = {
  'Africa': [
    { name: 'Algeria', code: 'DZ' }, { name: 'Angola', code: 'AO' },
    { name: 'Cameroon', code: 'CM' }, { name: 'Egypt', code: 'EG' },
    { name: 'Ethiopia', code: 'ET' }, { name: 'Ghana', code: 'GH' },
    { name: 'Kenya', code: 'KE' }, { name: 'Morocco', code: 'MA' },
    { name: 'Nigeria', code: 'NG' }, { name: 'South Africa', code: 'ZA' },
    { name: 'Tanzania', code: 'TZ' }, { name: 'Tunisia', code: 'TN' },
    { name: 'Uganda', code: 'UG' }
  ],
  'Antarctica': [
    { name: 'Antarctica', code: 'AQ' }
  ],
  'Asia': [
    { name: 'Bangladesh', code: 'BD' }, { name: 'China', code: 'CN' },
    { name: 'India', code: 'IN' }, { name: 'Indonesia', code: 'ID' },
    { name: 'Iran', code: 'IR' }, { name: 'Iraq', code: 'IQ' },
    { name: 'Israel', code: 'IL' }, { name: 'Japan', code: 'JP' },
    { name: 'Malaysia', code: 'MY' }, { name: 'Nepal', code: 'NP' },
    { name: 'Pakistan', code: 'PK' }, { name: 'Philippines', code: 'PH' },
    { name: 'Saudi Arabia', code: 'SA' }, { name: 'Singapore', code: 'SG' },
    { name: 'South Korea', code: 'KR' }, { name: 'Sri Lanka', code: 'LK' },
    { name: 'Thailand', code: 'TH' }, { name: 'Turkey', code: 'TR' },
    { name: 'United Arab Emirates', code: 'AE' }, { name: 'Vietnam', code: 'VN' }
  ],
  'Europe': [
    { name: 'Austria', code: 'AT' }, { name: 'Belgium', code: 'BE' },
    { name: 'Czech Republic', code: 'CZ' }, { name: 'Denmark', code: 'DK' },
    { name: 'Finland', code: 'FI' }, { name: 'France', code: 'FR' },
    { name: 'Germany', code: 'DE' }, { name: 'Greece', code: 'GR' },
    { name: 'Hungary', code: 'HU' }, { name: 'Ireland', code: 'IE' },
    { name: 'Italy', code: 'IT' }, { name: 'Netherlands', code: 'NL' },
    { name: 'Norway', code: 'NO' }, { name: 'Poland', code: 'PL' },
    { name: 'Portugal', code: 'PT' }, { name: 'Romania', code: 'RO' },
    { name: 'Russia', code: 'RU' }, { name: 'Spain', code: 'ES' },
    { name: 'Sweden', code: 'SE' }, { name: 'Switzerland', code: 'CH' },
    { name: 'Ukraine', code: 'UA' }, { name: 'United Kingdom', code: 'GB' }
  ],
  'North America': [
    { name: 'Canada', code: 'CA' }, { name: 'Costa Rica', code: 'CR' },
    { name: 'Cuba', code: 'CU' }, { name: 'Dominican Republic', code: 'DO' },
    { name: 'Guatemala', code: 'GT' }, { name: 'Jamaica', code: 'JM' },
    { name: 'Mexico', code: 'MX' }, { name: 'Panama', code: 'PA' },
    { name: 'United States', code: 'US' }
  ],
  'Oceania': [
    { name: 'Australia', code: 'AU' }, { name: 'Fiji', code: 'FJ' },
    { name: 'New Zealand', code: 'NZ' }, { name: 'Papua New Guinea', code: 'PG' }
  ],
  'South America': [
    { name: 'Argentina', code: 'AR' }, { name: 'Bolivia', code: 'BO' },
    { name: 'Brazil', code: 'BR' }, { name: 'Chile', code: 'CL' },
    { name: 'Colombia', code: 'CO' }, { name: 'Ecuador', code: 'EC' },
    { name: 'Paraguay', code: 'PY' }, { name: 'Peru', code: 'PE' },
    { name: 'Uruguay', code: 'UY' }, { name: 'Venezuela', code: 'VE' }
  ]
};

export const statesByCountry = {
  'IN': [
    'Andhra Pradesh', 'Arunachal Pradesh', 'Assam', 'Bihar', 'Chhattisgarh',
    'Goa', 'Gujarat', 'Haryana', 'Himachal Pradesh', 'Jharkhand', 'Karnataka',
    'Kerala', 'Madhya Pradesh', 'Maharashtra', 'Manipur', 'Meghalaya', 'Mizoram',
    'Nagaland', 'Odisha', 'Punjab', 'Rajasthan', 'Sikkim', 'Tamil Nadu',
    'Telangana', 'Tripura', 'Uttar Pradesh', 'Uttarakhand', 'West Bengal',
    'Delhi', 'Jammu and Kashmir', 'Ladakh', 'Chandigarh', 'Puducherry',
    'Andaman and Nicobar Islands', 'Dadra and Nagar Haveli', 'Lakshadweep'
  ],
  'US': [
    'Alabama', 'Alaska', 'Arizona', 'Arkansas', 'California', 'Colorado',
    'Connecticut', 'Delaware', 'Florida', 'Georgia', 'Hawaii', 'Idaho',
    'Illinois', 'Indiana', 'Iowa', 'Kansas', 'Kentucky', 'Louisiana', 'Maine',
    'Maryland', 'Massachusetts', 'Michigan', 'Minnesota', 'Mississippi',
    'Missouri', 'Montana', 'Nebraska', 'Nevada', 'New Hampshire', 'New Jersey',
    'New Mexico', 'New York', 'North Carolina', 'North Dakota', 'Ohio',
    'Oklahoma', 'Oregon', 'Pennsylvania', 'Rhode Island', 'South Carolina',
    'South Dakota', 'Tennessee', 'Texas', 'Utah', 'Vermont', 'Virginia',
    'Washington', 'West Virginia', 'Wisconsin', 'Wyoming'
  ],
  'GB': ['England', 'Scotland', 'Wales', 'Northern Ireland'],
  'CA': [
    'Alberta', 'British Columbia', 'Manitoba', 'New Brunswick',
    'Newfoundland and Labrador', 'Nova Scotia', 'Ontario', 'Prince Edward Island',
    'Quebec', 'Saskatchewan', 'Northwest Territories', 'Nunavut', 'Yukon'
  ],
  'AU': [
    'New South Wales', 'Victoria', 'Queensland', 'Western Australia',
    'South Australia', 'Tasmania', 'Northern Territory',
    'Australian Capital Territory'
  ],
  'CN': [
    'Beijing', 'Shanghai', 'Guangdong', 'Zhejiang', 'Jiangsu', 'Shandong',
    'Henan', 'Sichuan', 'Hubei', 'Hunan', 'Fujian', 'Anhui', 'Hebei',
    'Liaoning', 'Shaanxi', 'Yunnan', 'Jiangxi', 'Guangxi', 'Chongqing',
    'Tianjin', 'Heilongjiang', 'Jilin', 'Guizhou', 'Gansu', 'Inner Mongolia',
    'Xinjiang', 'Tibet', 'Hainan', 'Ningxia', 'Qinghai', 'Shanxi'
  ],
  'DE': [
    'Baden-Württemberg', 'Bavaria', 'Berlin', 'Brandenburg', 'Bremen',
    'Hamburg', 'Hesse', 'Lower Saxony', 'Mecklenburg-Vorpommern',
    'North Rhine-Westphalia', 'Rhineland-Palatinate', 'Saarland', 'Saxony',
    'Saxony-Anhalt', 'Schleswig-Holstein', 'Thuringia'
  ],
  'FR': [
    'Île-de-France', 'Provence-Alpes-Côte d\'Azur', 'Auvergne-Rhône-Alpes',
    'Occitanie', 'Nouvelle-Aquitaine', 'Hauts-de-France', 'Grand Est',
    'Brittany', 'Normandy', 'Pays de la Loire', 'Centre-Val de Loire',
    'Bourgogne-Franche-Comté', 'Corsica'
  ],
  'BR': [
    'São Paulo', 'Rio de Janeiro', 'Minas Gerais', 'Bahia', 'Paraná',
    'Rio Grande do Sul', 'Pernambuco', 'Ceará', 'Pará', 'Santa Catarina',
    'Maranhão', 'Goiás', 'Amazonas', 'Espírito Santo', 'Paraíba',
    'Mato Grosso', 'Distrito Federal', 'Mato Grosso do Sul', 'Piauí',
    'Alagoas', 'Rio Grande do Norte', 'Sergipe', 'Tocantins', 'Rondônia',
    'Acre', 'Amapá', 'Roraima'
  ],
  'JP': [
    'Tokyo', 'Osaka', 'Kanagawa', 'Aichi', 'Hokkaido', 'Fukuoka', 'Saitama',
    'Chiba', 'Hyogo', 'Kyoto', 'Shizuoka', 'Hiroshima', 'Niigata', 'Miyagi',
    'Nagano', 'Gifu', 'Ibaraki', 'Kumamoto', 'Okinawa', 'Nara'
  ],
  'MX': [
    'Aguascalientes', 'Baja California', 'Campeche', 'Chiapas', 'Chihuahua',
    'Mexico City', 'Coahuila', 'Colima', 'Durango', 'Guanajuato', 'Guerrero',
    'Hidalgo', 'Jalisco', 'Mexico State', 'Michoacán', 'Morelos', 'Nayarit',
    'Nuevo León', 'Oaxaca', 'Puebla', 'Querétaro', 'Quintana Roo',
    'San Luis Potosí', 'Sinaloa', 'Sonora', 'Tabasco', 'Tamaulipas',
    'Tlaxcala', 'Veracruz', 'Yucatán', 'Zacatecas'
  ],
  'IT': [
    'Lombardy', 'Lazio', 'Campania', 'Veneto', 'Sicily', 'Emilia-Romagna',
    'Piedmont', 'Puglia', 'Tuscany', 'Calabria', 'Sardinia', 'Liguria',
    'Marche', 'Abruzzo', 'Trentino-Alto Adige', 'Friuli Venezia Giulia',
    'Umbria', 'Basilicata', 'Molise', 'Valle d\'Aosta'
  ],
  'ES': [
    'Andalusia', 'Catalonia', 'Madrid', 'Valencia', 'Galicia', 'Castile and León',
    'Basque Country', 'Castilla-La Mancha', 'Canary Islands', 'Murcia',
    'Aragon', 'Extremadura', 'Balearic Islands', 'Asturias', 'Navarre',
    'Cantabria', 'La Rioja'
  ],
  'RU': [
    'Moscow', 'Saint Petersburg', 'Novosibirsk Oblast', 'Sverdlovsk Oblast',
    'Krasnodar Krai', 'Tatarstan', 'Chelyabinsk Oblast', 'Nizhny Novgorod Oblast',
    'Samara Oblast', 'Rostov Oblast', 'Bashkortostan', 'Krasnoyarsk Krai'
  ],
  'PK': [
    'Punjab', 'Sindh', 'Khyber Pakhtunkhwa', 'Balochistan',
    'Islamabad Capital Territory', 'Azad Kashmir', 'Gilgit-Baltistan'
  ],
  'BD': [
    'Dhaka', 'Chittagong', 'Rajshahi', 'Khulna', 'Sylhet',
    'Barisal', 'Rangpur', 'Mymensingh'
  ],
  'ZA': [
    'Gauteng', 'Western Cape', 'KwaZulu-Natal', 'Eastern Cape',
    'Free State', 'Limpopo', 'Mpumalanga', 'North West', 'Northern Cape'
  ],
  'NG': [
    'Lagos', 'Kano', 'Rivers', 'Oyo', 'Kaduna', 'Abuja FCT', 'Anambra',
    'Ogun', 'Delta', 'Edo', 'Enugu', 'Imo', 'Katsina', 'Borno'
  ],
  'EG': [
    'Cairo', 'Alexandria', 'Giza', 'Sharkia', 'Dakahlia', 'Beheira',
    'Minya', 'Qalyubia', 'Sohag', 'Asyut', 'Gharbia', 'Fayoum', 'Luxor', 'Aswan'
  ],
  'KE': [
    'Nairobi', 'Mombasa', 'Kisumu', 'Nakuru', 'Kiambu', 'Machakos',
    'Kajiado', 'Uasin Gishu', 'Meru', 'Kilifi'
  ],
  'SA': [
    'Riyadh', 'Makkah', 'Eastern Province', 'Asir', 'Madinah',
    'Jazan', 'Qassim', 'Tabuk', 'Hail', 'Najran'
  ],
  'AE': [
    'Abu Dhabi', 'Dubai', 'Sharjah', 'Ajman', 'Umm Al Quwain',
    'Ras Al Khaimah', 'Fujairah'
  ],
  'TR': [
    'Istanbul', 'Ankara', 'Izmir', 'Bursa', 'Antalya', 'Adana',
    'Konya', 'Gaziantep', 'Mersin', 'Kayseri', 'Trabzon'
  ],
  'NZ': [
    'Auckland', 'Wellington', 'Canterbury', 'Waikato', 'Bay of Plenty',
    'Otago', 'Manawatu-Wanganui', 'Hawke\'s Bay', 'Taranaki', 'Southland'
  ],
  'ID': [
    'Jakarta', 'West Java', 'East Java', 'Central Java', 'North Sumatra',
    'Banten', 'South Sulawesi', 'Bali', 'West Sumatra', 'Lampung',
    'South Sumatra', 'Riau', 'East Kalimantan', 'Yogyakarta'
  ],
  'TH': [
    'Bangkok', 'Chiang Mai', 'Phuket', 'Chonburi', 'Nakhon Ratchasima',
    'Khon Kaen', 'Surat Thani', 'Udon Thani', 'Songkhla', 'Nonthaburi'
  ],
  'PH': [
    'Metro Manila', 'Cebu', 'Davao', 'Calabarzon', 'Central Luzon',
    'Western Visayas', 'Central Visayas', 'Northern Mindanao', 'Ilocos Region'
  ],
  'MY': [
    'Selangor', 'Johor', 'Sabah', 'Sarawak', 'Perak', 'Penang',
    'Pahang', 'Kedah', 'Kelantan', 'Melaka', 'Kuala Lumpur', 'Putrajaya'
  ],
  'VN': [
    'Ho Chi Minh City', 'Hanoi', 'Da Nang', 'Hai Phong', 'Can Tho',
    'Binh Duong', 'Dong Nai', 'Khanh Hoa', 'Lam Dong', 'Quang Ninh'
  ],
  'KR': [
    'Seoul', 'Busan', 'Incheon', 'Daegu', 'Daejeon', 'Gwangju', 'Ulsan',
    'Gyeonggi', 'Gangwon', 'Chungbuk', 'Chungnam', 'Jeonbuk', 'Jeonnam',
    'Gyeongbuk', 'Gyeongnam', 'Jeju'
  ],
  'AR': [
    'Buenos Aires', 'Córdoba', 'Santa Fe', 'Mendoza', 'Tucumán',
    'Entre Ríos', 'Salta', 'Misiones', 'Chaco', 'Santiago del Estero'
  ],
  'CL': [
    'Santiago Metropolitan', 'Valparaíso', 'Biobío', 'Maule', 'Araucanía',
    'Los Lagos', 'O\'Higgins', 'Coquimbo', 'Antofagasta', 'Los Ríos'
  ],
  'CO': [
    'Bogotá', 'Antioquia', 'Valle del Cauca', 'Cundinamarca', 'Atlántico',
    'Santander', 'Bolívar', 'Nariño', 'Tolima', 'Boyacá'
  ],
  'PE': [
    'Lima', 'Arequipa', 'La Libertad', 'Piura', 'Cusco', 'Junín',
    'Lambayeque', 'Cajamarca', 'Puno', 'Ancash'
  ]
};

export const daysOfWeek = [
  'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'
];
