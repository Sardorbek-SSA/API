from rest_framework import serializers
from .models import Author, Book

class AuthorSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    fullname = serializers.CharField(max_length=50)
    year = serializers.IntegerField()
    country = serializers.CharField(max_length=50)
    
    def validate(self, attrs):
        
        fullname = (attrs.get('fullname') or '').strip().lower()
        year  = int(attrs.get('year'))
        country = (attrs.get('country') or '').strip().lower()
        
        if not fullname or fullname.isdigit():
            raise serializers.ValidationError({'fullname':'Fullname can\'t be empty or number'})
        
        if year < 0:
            raise serializers.ValidationError({'year':'Year must be positive integer'})
        
        if country.isdigit():
            raise serializers.ValidationError({'country':'Country must be string'})
        
        return attrs
    
    def create(self, validated_data):
        return Author.objects.create(**validated_data)
    
    def update(self, instance, validated_data):
        instance.fullname = validated_data.get('fullname', instance.fullname)
        instance.year = validated_data.get('year', instance.year)
        instance.country = validated_data.get('country', instance.country)
        instance.save()
        return instance
    
    
class BookSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length=150)
    author = serializers.PrimaryKeyRelatedField(queryset=Author.objects.all())
    desc = serializers.CharField()
    year = serializers.IntegerField()
    price = serializers.IntegerField()
    
    def validate(self, attrs):
        
        name = (attrs.get('name') or '').strip().lower()
        desc = (attrs.get('desc') or '').strip().lower()
        author_id = attrs.get('author')
        year = attrs.get('year')
        price = attrs.get('price')

        if name.isdigit() or not name:
            raise serializers.ValidationError({'name':'Name can\'t be empty or number'})
        
        if not desc:
            raise serializers.ValidationError({'desc':'Description can\'t be empty'})
        
        if author_id is None or not isinstance(author_id, int) or author_id <= 0:
            raise serializers.ValidationError({'author':'Author must be included and must be positive integer'})
        
        if not Author.objects.filter(id=author_id).exists():
            raise serializers.ValidationError({'author':f'The author with this {author_id} id doesn\'t exists'})
        
        if year < 0:
            raise serializers.ValidationError({'year':'Year must be positive integer'})
        
        if price < 0:
            raise serializers.ValidationError({'price':'Price must be positive integer'})
        
        return attrs
    
    def create(self, validated_data):
        return Book.objects.create(**validated_data)
    
    def update(self, instance, validated_data):
        instance.name = validated_data.get('name', instance.name)
        instance.author = validated_data.get('author', instance.author)
        instance.desc = validated_data.get('desc', instance.desc)
        instance.year = validated_data.get('year', instance.year)
        instance.price = validated_data.get('price', instance.price)
        instance.save()
        return instance
        