from django.core.management.base import BaseCommand
from dotenv import load_dotenv
import openai
from conversations.models import Convo
import os
class Command(BaseCommand):
    help = 'Simulates conversations about favorite foods between two AI instances'

    def add_arguments(self, parser):
        parser.add_argument('--count', type=int, default=2, 
                          help='Number of conversations to simulate')

    def handle(self, *args, **options):
        self.stdout.write('Starting conversation simulation...')
        count = options['count']
        
        load_dotenv()
        client = openai.OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

        for i in range(count):
            try:
                # question
                question_response = client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {"role": "system", "content": "You are interviewing someone about their food preferences. Ask them about their top 3 favorite foods in a natural way."},
                        {"role": "user", "content": "Start the interview about favorite foods."}
                    ]
                )
                question = question_response.choices[0].message.content

                # answer
                answer_response = client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {"role": "system", "content": """You are responding to questions about food. Be either a vegan/vegetarian or not.
                        After your natural response, add a new line and provide the information in this exact format:
                        FOODS: food1, food2, food3
                        DIETARY: yes/no (yes if vegan/vegetarian, no if not)"""},
                        {"role": "user", "content": question}
                    ]
                )
                answer = answer_response.choices[0].message.content
                # parse
                try:
                    # split the part when FOODS to extract foods and sepperate part of 'natural response'
                    parts = answer.split('\nFOODS:')
                    natural_response = parts[0].strip()
                    
                    # split foods and diet
                    structured_data = parts[1].strip()
                    foods_part, dietary_part = structured_data.split('\nDIETARY:')
                    print(dietary_part)
                    # split foods and get diet
                    foods = [f.strip() for f in foods_part.strip().split(',')][:3]
                    is_vegan_vegetarian = dietary_part.strip().lower() == 'yes' # variable will be false if condition not met

                    # Ensure we have exactly 3 foods
                    while len(foods) < 3:
                        foods.append("Not specified")

                    # Save to database
                    convo = Convo.objects.create(
                        question=question,
                        answer=natural_response,  # Store only the natural response part
                        first_favourite_food=foods[0],
                        second_favourite_food=foods[1],
                        third_favourite_food=foods[2],
                        vegans_vegetarian=is_vegan_vegetarian
                    )

                    lengths = convo.print_lengths() # for quick debug if something goes wrong (exceeding limit)
                    self.stdout.write(f'Field lengths for conversation {i+1}: {lengths}')
                except Exception as e:
                    self.stdout.write(self.style.ERROR(f'Error parsing response in conversation {i+1}: {str(e)}'))
                    continue

                self.stdout.write(f'Completed conversation {i+1}/{count}')

            except Exception as e:
                self.stdout.write(self.style.ERROR(f'Error in conversation {i+1}: {str(e)}'))
                continue

        self.stdout.write(self.style.SUCCESS(f'Successfully simulated {count} conversations'))