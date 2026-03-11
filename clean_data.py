def clean_data(raw_data):
    clean_data = []

    for item in raw_data:
        clean_data.append(
            {
                'id':item['id'],
                    'title':item['title'],
                    'price':item['price'],
                    'description':item['description'],
                    'category':item['category'],
                    'rating_rate':item['rating']['rate'],
                    'rating_count':item['rating']['count'],
            }
        )
    return clean_data
