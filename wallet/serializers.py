from rest_framework import serializers

from wallet.models import Transaction
from django.contrib.auth.models import User

# class HandleTransactionSerializer(serializers.)

class BaseMeta:

    model = Transaction
    # fields = ['id', 'sender', 'receiver', 'amount', 'status', 'created_at']
    # read_only_fields = fields

class HistorySerializer(serializers.ModelSerializer):

    class Meta(BaseMeta):

        # model = Transaction
        fields = ['id', 'sender', 'receiver', 'amount', 'status', 'created_at']
        read_only_fields = ['id', 'sender', 'receiver', 'amount', 'status', 'created_at'] 

class TransactionSerialiser(serializers.ModelSerializer):

    def validate(self, validated_data):

        if validated_data['amount'] < 0:
            raise serializers.ValidationError({'amount': 'Amount must be positive'})   

        return validated_data
    
    def create(self, validated_data):

        current_user = self.context['request'].user
        is_tranfer = validated_data.get('receiver', None)

        data = {
            'receiver' : validated_data['receiver'] if is_tranfer else current_user,
            'amount' : validated_data['amount'],
            'status' : 'success',
            'type' : Transaction.TRANSFERT if is_tranfer else Transaction.TOPUP
        }

        if is_tranfer: data['sender'] =  current_user

        return super().create(data)

    # class Meta:

    #     model = Transaction
    #     fields = ['id', 'sender', 'receiver', 'amount', 'status', 'created_at']

class TransfertSerializer(TransactionSerialiser):

    def validate(self, validated_data):

        validated_data = super().validate(validated_data)
        current_user = self.context['request'].user

        if False: # check balance
            raise serializers.ValidationError({'amount': 'Amount greater than balance'})
        
        receiver = validated_data['receiver']

        if receiver == current_user:
            raise serializers.ValidationError({'receiver': 'Cannot make transfer to ownself'})
        
        if not User.objects.filter(pk=receiver).exists():
            raise serializers.ValidationError({'receiver': 'Receiver does not exists'})

        return validated_data
    
    class Meta(BaseMeta):

        read_only_fields = ['id', 'sender', 'status', 'created_at']

class TopupSerializer(TransactionSerialiser):

    user_id = serializers.SerializerMethodField()
    topup_amount = serializers.SerializerMethodField()

    def get_topup_amount(self, obj):
        return obj.amount
    
    def get_user_id(self, obj):
        return obj.receiver.id

    def validate(self, validated_data):

        if validated_data['amount'] > 10000:
            raise serializers.ValidationError({'amount': 'Amount must be less than 10000'})         

        return super().validate(validated_data)
    
    class Meta(BaseMeta):

        fields = [
            'user_id', 
            # 'balance',
            'topup_amount',
            'amount',
            'created_at'
        ]
        read_only_fields = ['user_id',  'topup_amount', 'created_at']




    
