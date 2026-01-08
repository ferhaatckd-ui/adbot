AG=isinstance
A3=open
t=input
d=list
a=ValueError
T=str
K=len
F=int
E=getattr
B=Exception
import asyncio as L,random as c
from telethon import TelegramClient as P,events as C,Button as D,functions as A4,types
from telethon.sessions import StringSession as O
import os,json as u,time as Z
from collections import deque as A5
from telethon.errors import FloodWaitError as v,MessageNotModifiedError as n
from telethon.errors.rpcerrorlist import AuthKeyDuplicatedError as w,AuthKeyUnregisteredError as x
from telethon.tl.functions.account import UpdateProfileRequest as A6
from telethon.tl.functions.photos import UploadProfilePhotoRequest as AH
from telethon.tl.functions.channels import JoinChannelRequest as BB
import socks as h

H=F(t('Enter your Telegram ID: '))
Q=F(t('Enter your API ID: '))
R=t('Enter your API hash: ')
AI=t('Enter your bot token: ')
o=F(t('Enter the maximum number of accounts (0=unlimited): '))

A={}
I={}
S={}
i={}
q={}
f={}
Y={}
j={}
AJ={}
V={}
A7={}
J={}
M={}
U={}
X={}
b=None
e=None

def BC(sender_id, phone):
	"""Check if sender_id is in the owner_ids list for this phone"""
	owner_ids = A.get(phone, {}).get('owner_ids', [])
	return sender_id in owner_ids

async def N(event,text):
	C=text;A=event
	try:
		D=E(E(A,'message',None),'message',None)or E(A,'raw_text',None)
		if D==C:return
		await A.edit(C)
	except n:pass
	except B:
		try:await A.respond(C)
		except B:pass

def g(message):
	try:A=Z.strftime('%Y-%m-%d %H:%M:%S',Z.localtime());print(f"[{A}] {message}")
	except B:pass

def r():
	try:return y(K(A),F(o))
	except B:return True

def y(current_count,limit):
	A=limit
	try:
		if F(A)==0:return True
		return F(current_count)<F(A)
	except B:return True

def s():return'Maximum accounts logged in. Logout others to login new accounts'

def A8(phone):
	B=phone;A=A7.get(B)
	if AG(A,dict):return A
	A={};A7[B]=A;return A

def AK(phone,key):
	try:return A8(phone).get(key)
	except B:return

def z(phone,key,seconds):
	C=seconds
	try:A=F(E(C,'seconds',C)or 0)
	except B:A=0
	try:A8(phone)[key]=Z.time()+max(0,A)
	except B:pass
	return A

def AY(phone,key):
	try:
		A=AK(phone,key)
		if A and A>Z.time():return max(0,A-Z.time())
	except B:pass
	return 0

async def A9(phone):
	B=phone;A=I.get(B)
	if A and not A.done():
		S[B]=True;A.cancel()
		try:await A
		except L.CancelledError:pass
		I[B]=None

G=P(O(),Q,R).start(bot_token=AI)

def k():
	with A3('accounts.json','w')as B:u.dump({B:{'session':A['session'],'owner_ids':A['owner_ids'],'expires_at':A['expires_at'],'proxy':A.get('proxy')}for(B,A)in A.items()},B)

def AL():
	if os.path.exists('accounts.json'):
		with A3('accounts.json','r')as D:
			E=u.load(D)
			for(G,B)in E.items():
				if B.get('expires_at',0)>F(Z.time()):
					C=B.get('proxy')
					owner_ids = B.get('owner_ids', [])
					if not owner_ids and 'owner_id' in B:
						owner_ids = [B['owner_id']]
					A[G]={'session':B['session'],'owner_ids':owner_ids,'expires_at':B['expires_at'],'proxy':C,'client':P(O(B['session']),Q,R,proxy=C)if C else P(O(B['session']),Q,R)}

AL()

async def W(phone):
	C=phone;D=A[C]['client']
	if not D.is_connected():
		try:await D.connect()
		except B:
			try:
				E=A[C].get('proxy')
				try:await D.disconnect()
				except B:pass
				F=P(O(A[C]['session']),Q,R,proxy=E)if E else P(O(A[C]['session']),Q,R);A[C]['client']=F;await F.connect()
			except B:raise

async def A0(phone):
	C=phone;F=AJ.setdefault(C,L.Lock())
	async with F:
		try:await A[C]['client'].disconnect()
		except B:pass
		D=A[C].get('proxy');E=P(O(A[C]['session']),Q,R,proxy=D)if D else P(O(A[C]['session']),Q,R);A[C]['client']=E;await E.connect();A[C]['handlers_registered']=False;m(C)
		try:await A[C]['client'].send_message('me','✅ Connection restored.')
		except B:pass

def A1(link):
	C=link
	try:
		if not AG(C,T):return
		if not C.startswith('https://t.me/'):return
		D=C.replace('https://t.me/','');D=D.split('?')[0].strip('/');A=D.split('/')
		if K(A)<2:return
		if A[0]=='c'and K(A)>=3:G=F(A[1]);E=F(A[2]);H=F(f"-100{G}");return'peer_id',H,E
		I=A[0];E=F(A[1]);return'username',I,E
	except B:return

def AA(proxy_str):
	A=(proxy_str or'').strip()
	if not A:raise a('Empty proxy string')
	if'@'in A:
		E,G=A.split('@',1)
		if':'not in E or':'not in G:raise a('Expected username:password@host:port')
		H,I=E.split(':',1);B,C=G.split(':',1);D=F(C);return h.SOCKS5,B,D,True,H,I
	else:
		if':'not in A:raise a('Expected host:port or username:password@host:port')
		B,C=A.split(':',1);D=F(C)
	return h.SOCKS5,B,D

def AB(event):
	A=event
	try:C=E(A.message,'to_id',None);D=E(C,'user_id',None);return bool(A.is_private and D==A.sender_id)
	except B:return False

def AC():
	try:
		with A3('settings.json','w')as A:u.dump({'default_proxy':e},A)
	except B:pass

def AM():
	global b,e
	try:
		if os.path.exists('settings.json'):
			with A3('settings.json','r')as A:
				C=u.load(A);e=C.get('default_proxy')
				if e:
					try:b=AA(e)
					except B:b=None
	except B:b=None

AM()

async def AZ(reply_message,phone,copy_mode=False):
	D=reply_message;C=phone;await W(C);G=j.get(C)
	if G is None or G not in Y.get(C,{}):return 0,0,0
	g=Y[C][G];X=Z=a=0;O=i.get(C,60)
	for h in g:
		if S.get(C)or I.get(C)is None:break
		try:
			b=h.replace('https://t.me/','').split('/');K=b[0];P=F(b[1]);J=None
			if copy_mode:
				if E(D,'media',None):
					M=V.get(C)
					if not M:
						try:M=await D.download_media();V[C]=M
						except B:M=None
					Q=await A[C]['client'].send_file(K,file=M,caption=D.text or D.message or'',reply_to=P);J=E(Q,'id',None)
				else:Q=await A[C]['client'].send_message(entity=K,message=D.text or D.message,reply_to=P);J=E(Q,'id',None)
			else:
				try:
					k=await A[C]['client'](A4.messages.ForwardMessagesRequest(from_peer=E(D,'chat_id',None)or E(D,'peer_id',None),id=[D.id],to_peer=K,top_msg_id=P))
					for l in E(k,'updates',[]):
						d=E(l,'message',None)
						if d:J=E(d,'id',None);break
				except B:m=await A[C]['client'].forward_messages(K,D);J=E(m,'id',None)
			R=f.get(C)
			if R:
				N=f"https://t.me/{K}/{J}"if J else None
				try:
					if N:await A[C]['client'].send_message(R,f"✅ Message sent to {G} topic: [Open]({N})",link_preview=False)
					else:await A[C]['client'].send_message(R,f"✅ Message sent to {G} topic",link_preview=False)
				except B:
					try:
						e=f"✅ Message sent to {G} topic"
						if N:e+=f": {N}"
						for owner_id in A[C]['owner_ids']:
							try:await A[C]['client'].send_message(owner_id,e)
							except B:pass
					except B:pass
			X+=1;await L.sleep(c.uniform(O,O+1))
		except v as U:
			try:
				n=z(C,f"marketplaces:{G}",E(U,'seconds',O))
				try:await A[C]['client'].send_message('me',f"⏳ Flood wait on marketplace `{G}` for {n}s. Continuing other targets.")
				except B:pass
			except B:pass
			a+=1;continue
		except B as U:
			o=T(U).lower()
			try:
				if'disconnected'in o:await W(C);continue
			except B:pass
			Z+=1;continue
	return X,Z,a

async def Aa(reply_message,phone,copy_mode=False):
	D=reply_message;C=phone;await W(C);N=Y.get(C,{})
	if not N or D is None:return 0,0,0
	X=[]
	for h in N:
		try:
			j=N.get(h)or[]
			for k in j:X.append(k)
		except B:continue
	Z=a=b=0;O=i.get(C,60)
	for l in X:
		if S.get(C)or I.get(C)is None:break
		try:
			d=l.replace('https://t.me/','').split('/');J=d[0];P=F(d[1]);G=None
			if copy_mode:
				if E(D,'media',None):
					K=V.get(C)
					if not K:
						try:K=await D.download_media();V[C]=K
						except B:K=None
					Q=await A[C]['client'].send_file(J,file=K,caption=D.text or D.message or'',reply_to=P);G=E(Q,'id',None)
				else:Q=await A[C]['client'].send_message(entity=J,message=D.text or D.message,reply_to=P);G=E(Q,'id',None)
			else:
				try:
					m=await A[C]['client'](A4.messages.ForwardMessagesRequest(from_peer=E(D,'chat_id',None)or E(D,'peer_id',None),id=[D.id],to_peer=J,top_msg_id=P))
					for n in E(m,'updates',[]):
						e=E(n,'message',None)
						if e:G=E(e,'id',None);break
				except B:o=await A[C]['client'].forward_messages(J,D);G=E(o,'id',None)
			R=f.get(C)
			if R:
				M=f"https://t.me/{J}/{G}"if G else None
				try:
					if M:await A[C]['client'].send_message(R,f"✅ Message sent to topic: [Open]({M})",link_preview=False)
					else:await A[C]['client'].send_message(R,f"✅ Message sent to topic",link_preview=False)
				except B:
					try:
						g='✅ Message sent to topic'
						if M:g+=f": {M}"
						for owner_id in A[C]['owner_ids']:
							try:await A[C]['client'].send_message(owner_id,g)
							except B:pass
					except B:pass
			Z+=1;await L.sleep(c.uniform(O,O+1))
		except v as U:
			try:
				p=z(C,'topics',E(U,'seconds',O))
				try:await A[C]['client'].send_message('me',f"⏳ Flood wait while sending to topics for {p}s. Continuing other targets.")
				except B:pass
			except B:pass
			b+=1;continue
		except B as U:
			q=T(U).lower()
			try:
				if'disconnected'in q:await W(C);continue
			except B:pass
			a+=1;continue
	return Z,a,b

async def Ab(reply_message,phone,copy_mode=False):
	D=reply_message;C=phone;await W(C);P=Q=R=0;U=i.get(C,60)
	try:X=[A async for A in A[C]['client'].iter_dialogs()if A.is_group]
	except(w,x):
		try:await A0(C);X=[A async for A in A[C]['client'].iter_dialogs()if A.is_group]
		except B:X=[]
	except B:
		try:await A[C]['client'].send_message('me','⚠️ Error reading groups.')
		except B:pass
		return 0,0,0
	for O in X:
		if S.get(C)or I.get(C)is None:return P,Q,R
		try:
			if copy_mode:
				if D.media:
					K=V.get(C)
					if not K:
						try:K=await D.download_media();V[C]=K
						except B:K=None
					M=await A[C]['client'].send_file(O.id,file=K,caption=D.text or D.message or'');J=E(M,'id',None)
				else:M=await A[C]['client'].send_message(O.id,D.text or D.message,link_preview=False);J=M.id
			else:M=await A[C]['client'].forward_messages(O.id,D);J=M.id
			N=O.entity;Y=E(N,'title','Group');b=E(N,'username',None);Z=f.get(C)
			if Z:
				G=None
				if J and b:G=f"https://t.me/{b}/{J}"
				elif J and hasattr(N,'id')and E(N,'id'):
					try:e=F(E(N,'id'));G=f"https://t.me/c/{e}/{J}"
					except B:G=None
				try:
					if G:await A[C]['client'].send_message(Z,f"✅ Message sent to {Y}: [Open]({G})",link_preview=False)
					else:await A[C]['client'].send_message(Z,f"✅ Message sent to {Y} (no link available)",link_preview=False)
				except B:
					try:
						d=f"✅ Message sent to {Y}"
						if G:d+=f": {G}"
						for owner_id in A[C]['owner_ids']:
							try:await A[C]['client'].send_message(owner_id,d)
							except B:pass
					except B:pass
			P+=1;await L.sleep(c.uniform(U,U+1))
		except v as a:
			try:
				g=z(C,'groups',E(a,'seconds',U))
				try:await A[C]['client'].send_message('me',f"⏳ Flood wait while sending to groups for {g}s. Continuing other targets.")
				except B:pass
			except B:pass
			R+=1;continue
		except(w,x):
			try:await A0(C)
			except B:pass
			continue
		except B as a:
			h=T(a).lower()
			try:
				if'disconnected'in h:await W(C);continue
			except B:pass
			Q+=1;continue
	return P,Q,R

async def l(reply_message,command_event,phone,copy_mode=False):
	F=copy_mode;D=command_event;C=reply_message;A=phone;S[A]=False
	if I.get(A):
		I[A].cancel();I[A]=None
		try:await D.edit('🛑 Previous AdBot stopped.\nStarting a new one...')
		except n:pass
	try:
		if F and C and E(C,'media',None):
			if not V.get(A):H=await C.download_media();V[A]=H
	except B:pass
	G=L.create_task(p(C,D,A,F));G.add_done_callback(lambda t:I.pop(A,None));I[A]=G

def A2(phone):
	try:
		A=V.pop(phone,None)
		if A and os.path.exists(A):
			try:os.remove(A)
			except B:pass
	except B:pass

async def AN(reply_message,phone,dialog,copy_mode=False):
	M=dialog;D=reply_message;C=phone
	try:
		if copy_mode:
			if E(D,'media',None):
				J=V.get(C)
				if not J:
					try:J=await D.download_media();V[C]=J
					except B:J=None
				K=await A[C]['client'].send_file(M.id,file=J,caption=D.text or D.message or'');I=E(K,'id',None)
			else:K=await A[C]['client'].send_message(M.id,D.text or D.message,link_preview=False);I=E(K,'id',None)
		else:K=await A[C]['client'].forward_messages(M.id,D);I=E(K,'id',None)
		L=M.entity;N=E(L,'title','Group');P=E(L,'username',None);O=f.get(C)
		if O:
			G=None
			if I and P:G=f"https://t.me/{P}/{I}"
			elif I and hasattr(L,'id')and E(L,'id'):
				try:R=F(E(L,'id'));G=f"https://t.me/c/{R}/{I}"
				except B:G=None
			try:
				if G:await A[C]['client'].send_message(O,f"✅ Message sent to {N}: [Open]({G})",link_preview=False)
				else:await A[C]['client'].send_message(O,f"✅ Message sent to {N} (no link available)",link_preview=False)
			except B:
				try:
					Q=f"✅ Message sent to {N}"
					if G:Q+=f": {G}"
					for owner_id in A[C]['owner_ids']:
						try:await A[C]['client'].send_message(owner_id,Q)
						except B:pass
				except B:pass
		return True
	except B:raise

async def AO(reply_message,phone,platform_name,link,label,copy_mode=False):
	L=label;D=phone;C=reply_message;P=link.replace('https://t.me/','').split('/');I=P[0];M=F(P[1]);G=None
	if copy_mode:
		if E(C,'media',None):
			J=V.get(D)
			if not J:
				try:J=await C.download_media();V[D]=J
				except B:J=None
			N=await A[D]['client'].send_file(I,file=J,caption=C.text or C.message or'',reply_to=M);G=E(N,'id',None)
		else:N=await A[D]['client'].send_message(entity=I,message=C.text or C.message,reply_to=M);G=E(N,'id',None)
	else:
		try:
			S=await A[D]['client'](A4.messages.ForwardMessagesRequest(from_peer=E(C,'chat_id',None)or E(C,'peer_id',None),id=[C.id],to_peer=I,top_msg_id=M))
			for T in E(S,'updates',[]):
				Q=E(T,'message',None)
				if Q:G=E(Q,'id',None);break
		except B:U=await A[D]['client'].forward_messages(I,C);G=E(U,'id',None)
	O=f.get(D)
	if O:
		K=f"https://t.me/{I}/{G}"if G else None
		try:
			if K:await A[D]['client'].send_message(O,f"✅ Message sent to {L}: [Open]({K})",link_preview=False)
			else:await A[D]['client'].send_message(O,f"✅ Message sent to {L}",link_preview=False)
		except B:
			try:
				R=f"✅ Message sent to {L}"
				if K:R+=f": {K}"
				for owner_id in A[D]['owner_ids']:
					try:await A[D]['client'].send_message(owner_id,R)
					except B:pass
			except B:pass
	return True

async def p(reply_message,command_event,phone,copy_mode=False):
	a=copy_mode;Z=command_event;Q=reply_message;C=phone
	try:
		R=1;U=q.get(C,3600);V=i.get(C,60)
		while True:
			try:N=j.get(C);o=f"Groups & {N}"if N else'Groups & Forums';await Z.edit(f"🔄 AdBot is resuming... (Process #{R})\n⏱️ Group Delay: {V}s | Batch Delay: {U}s\n🎯 Mode: `{o}`")
			except n:pass
			except B:
				try:await W(C)
				except B:pass
			g=b=h=0;await W(C);N=j.get(C)
			if Q is None:R+=1;await L.sleep(U);continue
			J=[]
			try:J=[A async for A in A[C]['client'].iter_dialogs()if A.is_group]
			except(w,x):
				try:await A0(C);J=[A async for A in A[C]['client'].iter_dialogs()if A.is_group]
				except B:J=[]
			except B:
				try:await A[C]['client'].send_message('me','⚠️ Error reading groups.')
				except B:pass
				J=[]
			try:c.shuffle(J)
			except B:pass
			D={}
			if J:D['groups']=A5(J)
			if N:
				K=d((Y.get(C,{})or{}).get(N)or[])
				try:c.shuffle(K)
				except B:pass
				if K:D[f"marketplaces:{N}"]=A5(K)
			else:
				r=Y.get(C,{})or{}
				for(X,s)in d(r.items()):
					K=d(s or[])
					try:c.shuffle(K)
					except B:pass
					if K:D[f"topics:{X}"]=A5(K)
			O=[]
			while True:
				if S.get(C)or I.get(C)is None:break
				k=False
				for e in D.values():
					if e:k=True;break
				if not k:break
				if not O:O=[A for(A,B)in D.items()if B];c.shuffle(O)
				F=None
				while O:
					l=O.pop(0);e=D.get(l)
					if not e:continue
					F=l;break
				if not F:O=[];break
				P=None
				try:P=D[F].popleft()
				except B:continue
				try:
					if F=='groups':await AN(Q,C,P,a)
					else:t,X=F.split(':',1);u=f"{X} topic"if t in{'topics','marketplaces'}else'topic';await AO(Q,C,X,P,u,a)
					g+=1;await L.sleep(c.uniform(V,V+1))
				except v as M:
					y=z(C,F,E(M,'seconds',V));h+=1
					try:await A[C]['client'].send_message('me',f"⏳ Flood wait on `{F}` for {y}s. Continuing other targets.")
					except B:pass
					continue
				except(w,x):
					try:await A0(C)
					except B:pass
					try:D[F].appendleft(P)
					except B:pass
					b+=1;continue
				except B as M:
					f=T(M).lower()
					try:
						if'disconnected'in f:
							await W(C)
							try:D[F].appendleft(P)
							except B:pass
							continue
					except B:pass
					b+=1;continue
			if not S.get(C):
				m=f"✅ **Process #{R} Completed**\n📤 Sent: {g}\n❌ Failed: {b}\n⏳ Skipped: {h} (Flood Wait)\n🕒 Next round in {U}s..."
				try:await A[C]['client'].send_message('me',m)
				except B:
					try:await Z.reply(m)
					except n:pass
			R+=1;await L.sleep(U)
	except B as M:
		f=T(M).lower()
		if'disconnected'in f:
			try:await W(C)
			except B:pass
			try:I[C]=L.create_task(p(Q,Z,C,a));return
			except B:pass
		I[C]=None
		try:await A[C]['client'].send_message('me',f"❌ Stopped due to error: {M}")
		except B:
			try:
				for owner_id in A[C]['owner_ids']:
					try:await G.send_message(owner_id,f"❌ Account `{C}` stopped due to error: {M}")
					except B:pass
			except B:pass

@G.on(C.NewMessage(pattern='^/start$'))
async def AP(event):
	A=event
	if A.sender_id!=H:return
	B=[[D.inline('📞 Add Account',b'login')],[D.inline('▶️ Start All',b'start_all'),D.inline('⏹️ Stop All',b'stop_all')],[D.inline('⚙️ Settings',b'settings'),D.inline('❓ Help',b'help')],[D.inline('📋 Manage Accounts',b'manage_accounts')]];await A.reply('👋 **Welcome to AdBot Master Panel**',buttons=B)

@G.on(C.CallbackQuery(data=b'manage_accounts'))
async def AD(event):
	B=event
	if B.sender_id!=H:return
	if B.sender_id in J:await B.answer('⏳ Finish login first.');return
	if not A:await B.edit('❌ No accounts logged in.',buttons=[[D.inline('🔙 Back',b'back_main')]]);return
	C=[]
	for E in A:F='🟢'if I.get(E)else'🔴';C.append([D.inline(f"{F} {E}",f"acc_{E}")])
	C.append([D.inline('🔙 Back',b'back_main')]);await B.edit('📋 **Manage Accounts**',buttons=C)

@G.on(C.CallbackQuery(pattern=b'acc_(.*)'))
async def AQ(event):
	C=event
	if C.sender_id!=H:return
	if C.sender_id in J:await C.answer('⏳ Finish login first.',alert=True);return
	M.pop(C.sender_id,None);U.pop(C.sender_id,None);B=C.data.decode().split('_',1)[1]
	if B not in A:await C.answer('❌ Account not found.',alert=True);return
	E=I.get(B)is not None
	owner_ids_str = ', '.join(map(str, A[B]['owner_ids']))
	F=[[D.inline('🛑 Stop & Logout'if E else'🚪 Logout',f"logout_{B}")],[D.inline('⏹️ Stop'if E else'▶️ Start',f"toggle_{B}")],[D.inline('✏️ Change Name',f"name_{B}"),D.inline('📝 Change Bio',f"bio_{B}")],[D.inline('🖼️ Change Photo',f"pfp_{B}"),D.inline('👤 Manage Owner IDs',f"owners_{B}")],[D.inline('📢 Track Channel',f"track_{B}"),D.inline('🚀 Start via Link',f"startlink_{B}")],[D.inline('📨 Start Send via Link',f"startsendlink_{B}")],[D.inline('🌐 Set Proxy',f"proxy_{B}"),D.inline('🔙 Back',b'manage_accounts')]]
	G=f"📱 **Account:** `{B}`\n👥 Owner IDs: `{owner_ids_str}`\n⏳ Expires: {Z.strftime("%Y-%m-%d %H:%M",Z.localtime(A[B]["expires_at"]))}\n🔄 Status: {"🟢 Running"if E else"🔴 Stopped"}"
	await C.edit(G,buttons=F)

@G.on(C.CallbackQuery(pattern=b'owners_(.*)'))
async def BD(event):
	B=event
	if B.sender_id!=H:return
	if B.sender_id in J:await B.answer('⏳ Finish login first.',alert=True);return
	C=B.data.decode().split('_',1)[1]
	if C not in A:await B.answer('❌ Account not found.',alert=True);return
	owner_ids_str = ', '.join(map(str, A[C]['owner_ids']))
	M[B.sender_id]={'step':'await_owners','phone':C}
	await B.edit(f'👥 **Current Owner IDs:** `{owner_ids_str}`\n\nSend owner IDs separated by commas or spaces.\nExample: `123456789, 987654321` or `123456789 987654321`',buttons=[[D.inline('🔙 Back',b'manage_accounts')]])

@G.on(C.CallbackQuery(pattern=b'name_(.*)'))
async def Ac(event):
	B=event
	if B.sender_id!=H:return
	if B.sender_id in J:await B.answer('⏳ Finish login first.',alert=True);return
	C=B.data.decode().split('_',1)[1]
	if C not in A:await B.answer('❌ Account not found.',alert=True);return
	M[B.sender_id]={'step':'await_name','phone':C};await B.edit('✏️ Send the new name as `First [Last]`.',buttons=[[D.inline('🔙 Back',b'manage_accounts')]])

@G.on(C.CallbackQuery(pattern=b'bio_(.*)'))
async def Ad(event):
	B=event
	if B.sender_id!=H:return
	if B.sender_id in J:await B.answer('⏳ Finish login first.',alert=True);return
	C=B.data.decode().split('_',1)[1]
	if C not in A:await B.answer('❌ Account not found.',alert=True);return
	M[B.sender_id]={'step':'await_bio','phone':C};await B.edit('📝 Send the new bio text.',buttons=[[D.inline('🔙 Back',b'manage_accounts')]])

@G.on(C.CallbackQuery(pattern=b'pfp_(.*)'))
async def Ae(event):
	B=event
	if B.sender_id!=H:return
	if B.sender_id in J:await B.answer('⏳ Finish login first.',alert=True);return
	C=B.data.decode().split('_',1)[1]
	if C not in A:await B.answer('❌ Account not found.',alert=True);return
	M[B.sender_id]={'step':'await_pfp','phone':C};await B.edit('🖼️ Reply with a photo to set as profile picture.',buttons=[[D.inline('🔙 Back',b'manage_accounts')]])

@G.on(C.CallbackQuery(pattern=b'track_(.*)'))
async def Ag(event):
	B=event
	if B.sender_id!=H:return
	if B.sender_id in J:await B.answer('⏳ Finish login first.',alert=True);return
	C=B.data.decode().split('_',1)[1]
	if C not in A:await B.answer('❌ Account not found.',alert=True);return
	M[B.sender_id]={'step':'await_track','phone':C};await B.edit('📢 Send the track channel as @username.',buttons=[[D.inline('🔙 Back',b'manage_accounts')]])

@G.on(C.CallbackQuery(pattern=b'startlink_(.*)'))
async def Ah(event):
	B=event
	if B.sender_id!=H:return
	if B.sender_id in J:await B.answer('⏳ Finish login first.',alert=True);return
	C=B.data.decode().split('_',1)[1]
	if C not in A:await B.answer('❌ Account not found.',alert=True);return
	M[B.sender_id]={'step':'await_start_link','phone':C};await B.edit('🚀 Send the message link to start forwarding.',buttons=[[D.inline('🔙 Back',b'manage_accounts')]])

@G.on(C.CallbackQuery(pattern=b'startsendlink_(.*)'))
async def Ai(event):
	B=event
	if B.sender_id!=H:return
	if B.sender_id in J:await B.answer('⏳ Finish login first.',alert=True);return
	C=B.data.decode().split('_',1)[1]
	if C not in A:await B.answer('❌ Account not found.',alert=True);return
	M[B.sender_id]={'step':'await_start_send_link','phone':C};await B.edit('📨 Send the message link to start copy-send.',buttons=[[D.inline('🔙 Back',b'manage_accounts')]])

@G.on(C.CallbackQuery(pattern=b'proxy_(.*)'))
async def Aj(event):
	B=event
	if B.sender_id!=H:return
	if B.sender_id in J:await B.answer('⏳ Finish login first.',alert=True);return
	C=B.data.decode().split('_',1)[1]
	if C not in A:await B.answer('❌ Account not found.',alert=True);return
	M[B.sender_id]={'step':'await_proxy','phone':C};await B.edit('🌐 Send proxy as: TYPE HOST PORT [USER] [PASS] (TYPE: SOCKS5/HTTP)',buttons=[[D.inline('🔙 Back',b'manage_accounts')]])

@G.on(C.NewMessage)
async def Ak(event):
	C=event
	if C.sender_id!=H or C.sender_id not in M:return
	Z=M[C.sender_id];D=Z.get('phone')
	if not D or D not in A:M.pop(C.sender_id,None);await C.reply('❌ Account not found.');return
	G=(C.text or'').strip();J=Z.get('step')
	if J=='await_owners':
		try:
			import re
			raw_ids = re.split('[,\\s]+', G)
			owner_ids = [F(x.strip()) for x in raw_ids if x.strip().isdigit()]
			if not owner_ids:
				await C.reply('❌ No valid owner IDs found. Please send numeric IDs separated by commas or spaces.')
				return
			A[D]['owner_ids'] = owner_ids
			k()
			owner_ids_str = ', '.join(map(str, owner_ids))
			await C.reply(f'✅ Owner IDs updated to: `{owner_ids_str}`')
		except B as I:
			await C.reply(f'❌ Failed to update owner IDs: {I}')
		M.pop(C.sender_id, None)
		return
	if J=='await_name':
		E=[A for A in G.split()if A]
		if not E:await C.reply('❌ Provide a name, e.g., `John Doe`.');return
		S=E[0];T=' '.join(E[1:])if K(E)>1 else None
		try:
			await W(D);await A[D]['client'](A6(first_name=S,last_name=T))
			if T:await C.reply(f"✅ Name updated to {S} {T}.")
			else:await C.reply(f"✅ Name updated to {S}.")
		except B as I:await C.reply(f"❌ Failed to update name: {I}")
		M.pop(C.sender_id,None);return
	if J=='await_bio':
		try:await W(D);await A[D]['client'](A6(about=G));await C.reply('✅ Bio updated.')
		except B as I:await C.reply(f"❌ Failed to update bio: {I}")
		M.pop(C.sender_id,None);return
	if J=='await_pfp':
		U=await C.get_reply_message()
		if not U or not U.media:await C.reply('❌ Reply to a photo to set as profile picture.');return
		try:j=await U.download_media();m=await A[D]['client'].upload_file(j);await A[D]['client'](AH(file=m));await C.reply('✅ Profile picture updated.')
		except B as I:await C.reply(f"❌ Failed to update profile picture: {I}")
		M.pop(C.sender_id,None);return
	if J=='await_track':
		if not G.startswith('@'):await C.reply('❌ Send track channel as @username.');return
		f[D]=G;await C.reply(f"✅ Track channel set to {G}.");M.pop(C.sender_id,None);return
	if J=='await_start_link':
		L=A1(G)
		if not L:await C.reply('❌ Invalid message link.');return
		n,V,X=L
		try:
			N=await A[D]['client'].get_messages(V,ids=X)
			if not N:await C.reply('❌ Could not fetch the message.');M.pop(C.sender_id,None);return
			Y=await A[D]['client'].send_message('me','✅ Message fetched. Starting forwarding...');await l(N,Y,D,copy_mode=False);await C.reply('✅ Started forwarding.')
		except B as I:await C.reply(f"❌ Error: {I}")
		M.pop(C.sender_id,None);return
	if J=='await_start_send_link':
		L=A1(G)
		if not L:await C.reply('❌ Invalid message link.');return
		n,V,X=L
		try:
			N=await A[D]['client'].get_messages(V,ids=X)
			if not N:await C.reply('❌ Could not fetch the message.');M.pop(C.sender_id,None);return
			Y=await A[D]['client'].send_message('me','✅ Message fetched. Starting copy-send...');await l(N,Y,D,copy_mode=True);await C.reply('✅ Started sending.')
		except B as I:await C.reply(f"❌ Error: {I}")
		M.pop(C.sender_id,None);return
	if J=='await_proxy':
		E=[A for A in G.split()if A]
		if K(E)<3:await C.reply('❌ Provide proxy as: TYPE HOST PORT [USER] [PASS]');return
		o,b,c=E[0].upper(),E[1],F(E[2]);d=E[3]if K(E)>3 else None;e=E[4]if K(E)>4 else None;g=h.SOCKS5 if o=='SOCKS5'else h.HTTP;i=(g,b,c,True,d,e)if d or e else(g,b,c)
		try:await A[D]['client'].disconnect()
		except B:pass
		A[D]['proxy']=i;A[D]['client']=P(O(A[D]['session']),Q,R,proxy=i);await A[D]['client'].connect();k();await C.reply('✅ Proxy updated and client reconnected.');M.pop(C.sender_id,None)

@G.on(C.CallbackQuery(pattern=b'logout_(.*)'))
async def Al(event):
	C=event
	if C.sender_id!=H:return
	B=C.data.decode().split('_',1)[1]
	if B not in A:await C.answer('❌ Account not found.',alert=True);return
	if I.get(B):
		S[B]=True;I[B].cancel()
		try:await I[B]
		except L.CancelledError:pass
		I[B]=None
	A2(B);await A[B]['client'].disconnect();del A[B];k();g(f"Account logged out: {B} (total {K(A)})");await C.answer(f"✅ Account {B} logged out and removed.",alert=True);await AD(C)

@G.on(C.CallbackQuery(pattern=b'toggle_(.*)'))
async def Am(event):
	D=event
	if D.sender_id!=H:return
	if D.sender_id in J:await D.answer('⏳ Finish login first.',alert=True);return
	C=D.data.decode().split('_',1)[1]
	if C not in A:await D.answer('❌ Account not found.',alert=True);return
	if I.get(C):
		S[C]=True;I[C].cancel()
		try:await I[C]
		except L.CancelledError:pass
		I[C]=None;await D.answer(f"🛑 Account {C} stopped.",alert=True)
	else:
		E=await D.get_reply_message()
		if not E:await D.answer('⚠️ Reply to a message first.',alert=True);return
		S[C]=False
		try:F=await A[C]['client'].send_message('me',f"🚀 Starting forwarding for `{C}`...")
		except B as G:await D.answer(f"❌ Cannot start `{C}`: {G}",alert=True);return
		await l(E,F,C)
		try:await D.respond(f"✅ Started forwarding for {C}.")
		except B:pass
		await D.answer(f"▶️ Account {C} started.",alert=True)
	await AQ(D)

@G.on(C.CallbackQuery(data=b'login'))
async def An(event):
	B=event
	if B.sender_id!=H:return
	if not r():g(f"Login blocked: MAX_ACCOUNTS reached ({K(A)}/{o})");await B.answer(s(),alert=True);return
	J[B.sender_id]={'step':'login_choice'};C=[[D.inline('❌ Cancel Login',b'cancel_login')],[D.inline('🔙 Back',b'back_main')]];await B.edit('📞 Choose login method:\n\n1️⃣ Send **1** to login with phone number (OTP)\n2️⃣ Send **2** to login with StringSession\n3️⃣ Send **3** to login with phone using proxy\n4️⃣ Send **4** to login with StringSession using proxy\n\nℹ️ After login, you will be asked for Owner ID(s) - these are the user IDs that will control this adbot account.\nSend `cancel` at any time to abort.',buttons=C)

@G.on(C.CallbackQuery(data=b'start_all'))
async def Ao(event):
	B=event
	if B.sender_id!=H:return
	if B.sender_id in J:await B.answer('⏳ Finish login first.',alert=True);return
	if not A:await B.answer('⚠️ No accounts logged in.',alert=True);return
	X[B.sender_id]={'step':'await_link'};C=[[D.inline('🔙 Back',b'back_main')]];await B.edit('🔗 Send the message link to use for all accounts (e.g., https://t.me/username/123 or https://t.me/c/<chan_id>/<msg_id>).',buttons=C)

@G.on(C.CallbackQuery(data=b'stop_all'))
async def Ap(event):
	C=event
	if C.sender_id!=H:return
	if C.sender_id in J:await C.answer('⏳ Finish login first.',alert=True);return
	if not A:await C.answer('⚠️ No accounts logged in.',alert=True);return
	for B in d(I.keys()):
		if I.get(B):
			S[B]=True;I[B].cancel()
			try:await I[B]
			except L.CancelledError:pass
			I[B]=None;A2(B)
	await AE(C)

@G.on(C.CallbackQuery(data=b'settings'))
async def AR(event):
	A=event
	if A.sender_id!=H:return
	U.pop(A.sender_id,None);B=[[D.inline('⏱️ Group Delay',b'set_group'),D.inline('⏳ Batch Delay',b'set_process')],[D.inline('📢 Track Channel',b'set_track'),D.inline('🌐 Default Proxy',b'set_default_proxy')],[D.inline('🔙 Back',b'back_main')]];await A.edit('⚙️ **Settings Menu**',buttons=B)

@G.on(C.CallbackQuery(data=b'set_default_proxy'))
async def Aq(event):
	A=event
	if A.sender_id!=H:return
	U[A.sender_id]={'step':'await_default_proxy'};await A.edit('🌐 Send default proxy as `username:password@ip:port` or `ip:port`. Send `off` to clear.',buttons=[[D.inline('🔙 Back',b'settings')]])

@G.on(C.CallbackQuery(data=b'set_group'))
async def Ar(event):
	A=event
	if A.sender_id!=H:return
	U[A.sender_id]={'step':'await_group_delay_all'};await A.edit('⏱️ Send group delay in seconds (e.g., 60).',buttons=[[D.inline('🔙 Back',b'settings')]])

@G.on(C.CallbackQuery(data=b'set_process'))
async def As(event):
	A=event
	if A.sender_id!=H:return
	U[A.sender_id]={'step':'await_process_delay_all'};await A.edit('⏳ Send batch delay in seconds (e.g., 3600).',buttons=[[D.inline('🔙 Back',b'settings')]])

@G.on(C.CallbackQuery(data=b'set_track'))
async def At(event):
	A=event
	if A.sender_id!=H:return
	U[A.sender_id]={'step':'await_track_all'};await A.edit('📢 Send the track channel as @username.',buttons=[[D.inline('🔙 Back',b'settings')]])

@G.on(C.NewMessage)
async def Au(event):
	A=event;global b,e
	if A.sender_id!=H or A.sender_id not in U:return

@G.on(C.NewMessage)
async def Av(event):
	C=event
	if C.sender_id!=H or C.sender_id not in X:return
	G=X.get(C.sender_id)or{};J=G.get('step');E=(C.text or'').strip();P=E.lower()
	if P in{'cancel','/cancel'}:X.pop(C.sender_id,None);await C.reply('❌ Start All cancelled.');return
	if P in{'back','/back'}:
		X.pop(C.sender_id,None)
		try:await AP(C)
		except B:
			try:await C.reply('🔙 Back to menu. Use /start to open the panel.')
			except B:pass
		return
	if J=='await_link':
		L=A1(E)
		if not L:await C.reply('❌ Invalid message link. Send a valid Telegram message link (e.g., https://t.me/username/123 or https://t.me/c/<chan_id>/<msg_id>).');return
		G['source']=L;G['step']='await_mode';await C.reply('⚙️ Choose mode:\n1️⃣ Forward original message\n2️⃣ Copy and send the content\n\nSend `1` or `2`.');return
	if J=='await_mode':
		W=P
		if W in{'1','forward','fwd'}:Q=False
		elif W in{'2','copy','copy-send','send'}:Q=True
		else:await C.reply('❌ Invalid choice. Send `1` (forward) or `2` (copy).');return
		L=G.get('source')
		if not L:X.pop(C.sender_id,None);await C.reply('❌ Missing source message link. Start again with `/start_all`.');return
		if not A:X.pop(C.sender_id,None);await C.reply('⚠️ No accounts logged in. Use `/login` first.');return
		k,b,c=L;R=[];S=[];O=[]
		for D in A:
			try:
				if I.get(D):S.append(D);continue
				Y=A[D]['client'];d=b
				try:Z=await Y.get_messages(d,ids=c)
				except B as e:raise B(f"fetch error: {e}")
				if not Z:raise B('message not accessible')
				try:a=await Y.send_message('me',f"🚀 Starting {"copy-send"if Q else"forward"} for `{D}`...")
				except B:a=None
				await l(Z,a or C,D,Q);R.append(D)
			except B as V:O.append(f"{D}: {T(V)}");continue
		X.pop(C.sender_id,None);M=[]
		if R:M.append(f"✅ Started for: {", ".join(R)}")
		if S:M.append(f"⭐️ Skipped (already running): {", ".join(S)}")
		if O:g='; '.join(O[:5]);M.append(f"❌ Failed ({K(O)}): {g}")
		if not M:M.append('⚠️ Nothing started.')
		try:await C.reply('\n'.join(M))
		except B:pass
	G=U.get(C.sender_id);J=G and G.get('step');E=(C.text or'').strip()
	if E.lower()in{'back','/back'}:U.pop(C.sender_id,None);await AR(C);return
	if J=='await_default_proxy':
		U.pop(C.sender_id,None)
		if E.lower()in{'off','none','clear'}:h=None;j=None;AC();await C.reply('✅ Default proxy cleared.');return
		try:L=AA(E);h=L;j=E;AC();await C.reply('✅ Default proxy saved.')
		except B as V:await C.reply(f"❌ Invalid proxy format: {V}")
		return
	if J=='await_group_delay_all':
		U.pop(C.sender_id,None)
		try:N=F(E)
		except B:await C.reply('❌ Send an integer number of seconds.');return
		if not A:await C.reply('⚠️ No accounts logged in.');return
		for D in A:i[D]=N
		await C.reply(f"✅ Group delay set to {N}s for all accounts.");return
	if J=='await_process_delay_all':
		U.pop(C.sender_id,None)
		try:N=F(E)
		except B:await C.reply('❌ Send an integer number of seconds.');return
		if not A:await C.reply('⚠️ No accounts logged in.');return
		for D in A:q[D]=N
		await C.reply(f"✅ Batch delay set to {N}s for all accounts.");return
	if J=='await_track_all':
		U.pop(C.sender_id,None)
		if not E.startswith('@'):await C.reply('❌ Send track channel as @username.');return
		if not A:await C.reply('⚠️ No accounts logged in.');return
		for D in A:f[D]=E
		await C.reply(f"✅ Track channel set to {E} for all accounts.");return

@G.on(C.CallbackQuery(data=b'help'))
async def Aw(event):
	A=event
	if A.sender_id!=H:return
	B='**❓ AdBot Help Menu**\n\n➤ `/start` - Open main menu\n➤ `/login` - Add new account\n➤ `/start_all` - Start all accounts\n➤ `/stop_all` - Stop all accounts\n➤ `/group <seconds>` - Set group delay\n➤ `/process <seconds>` - Set batch delay\n➤ `/track @username` - Set track channel\n➤ `/set <platform>` - Save topic links\n➤ `/platform <platform>` - Enable platform mode\n➤ `/reset` - Disable platform mode\n➤ `/faq` - Show full FAQ\n➤ `/manage` - Manage accounts\n\n**Account Commands (DM to adbot):**\n➤ `.start` - Start forwarding\n➤ `.stop` - Stop forwarding\n➤ `.status` - Show status\n➤ `.join <link>` - Join group\n➤ `.name` - Show name\n➤ `.user` - Show username\n\nFt~ @Nostrus 🥀';C=[[D.inline('🔙 Back',b'back_main')]];await A.edit(B,buttons=C)

@G.on(C.CallbackQuery(data=b'back_main'))
async def AE(event):
	A=event
	if A.sender_id!=H:return
	J.pop(A.sender_id,None);M.pop(A.sender_id,None);U.pop(A.sender_id,None);X.pop(A.sender_id,None);B=[[D.inline('📞 Add Account',b'login')],[D.inline('▶️ Start All',b'start_all'),D.inline('⏹️ Stop All',b'stop_all')],[D.inline('⚙️ Settings',b'settings'),D.inline('❓ Help',b'help')],[D.inline('📋 Manage Accounts',b'manage_accounts')]];await A.edit('👋 **Welcome to AdBot Master Panel**',buttons=B)

@G.on(C.NewMessage(pattern='^/login$'))
async def Ax(event):
	B=event
	if B.sender_id!=H:return
	if not r():g(f"Login blocked: MAX_ACCOUNTS reached ({K(A)}/{o})");await B.reply(s());return
	J[B.sender_id]={'step':'login_choice'};await B.reply('📞 Choose login method:\n\n1️⃣ Send **1** to login with phone number (OTP)\n2️⃣ Send **2** to login with StringSession\n3️⃣ Send **3** to login with phone using proxy\n4️⃣ Send **4** to login with StringSession using proxy\n\nℹ️ After login, you will be asked for Owner ID(s) - these are the user IDs that will control this adbot account.\nSend `cancel` at any time to abort.')

@G.on(C.CallbackQuery(data=b'cancel_login'))
async def Ay(event):
	A=event
	if A.sender_id!=H:return
	C=J.pop(A.sender_id,None)
	try:
		D=C and C.get('temp_client')
		if D:await D.disconnect()
	except B:pass
	await A.answer('❌ Login cancelled.',alert=True);await AE(A)

@G.on(C.NewMessage)
async def Az(event):
	D=event
	if D.sender_id!=H or D.sender_id not in J:return
	C=J[D.sender_id];U=C['step'];A7=(D.text or'').strip();A2=A7.lower()
	if A2.startswith('/')and A2 not in{'/cancel'}:return
	if A2 in{'cancel','/cancel','stop','/stop'}:
		try:
			c=C.get('temp_client')
			if c:await c.disconnect()
		except B:pass
		del J[D.sender_id];await D.reply('❌ Login cancelled.');return
	if U=='login_choice':
		A1=A7
		if A1=='1':C['step']='phone_number';await D.reply('📞 Send your phone number (with country code, e.g., +1234567890).')
		elif A1=='2':C['step']='bot_session';await D.reply('📩 Send your Telethon StringSession string.')
		elif A1=='3':C['step']='proxy_details_phone';await D.reply('🌐 Send proxy as: TYPE HOST PORT [USER] [PASS] (TYPE: SOCKS5/HTTP)')
		elif A1=='4':C['step']='proxy_details_session';await D.reply('🌐 Send proxy as: TYPE HOST PORT [USER] [PASS] (TYPE: SOCKS5/HTTP)')
		else:await D.reply('❌ Invalid choice. Send **1**, **2**, **3**, or **4**.')
	elif U=='phone_number':
		G=D.text.strip();C['phone']=G;C['step']='waiting_code';N=P(O(),Q,R,proxy=b)if b else P(O(),Q,R);await N.connect()
		try:A3=await N.send_code_request(G);C['phone_code_hash']=A3.phone_code_hash;C['temp_client']=N;await D.reply('📩 Telegram code sent! Send the **code** you received.')
		except B as V:await D.reply(f"❌ Failed to send code: {V}");del J[D.sender_id]
	elif U=='waiting_code':
		A4=D.text.strip();G=C['phone'];n=C['phone_code_hash'];N=C['temp_client']
		try:await N.sign_in(G,A4,phone_code_hash=n);W=await N.get_me();M=O.save(N.session);C['session']=M;C['adbot_id']=F(E(W,'id',0)or 0);C['step']='owner_ids';await D.reply('👥 Send Owner ID(s) - the user ID(s) that will control this adbot account.\nSeparate multiple IDs with commas or spaces.\nExample: `123456789, 987654321` or `123456789 987654321`')
		except B as V:
			if'Two-step'in T(V)or'Two-factor'in T(V)or'password'in T(V).lower():C['step']='waiting_2fa';await D.reply('🔐 2FA enabled. Send your **password**.')
			else:await D.reply(f"❌ Login failed: {V}");del J[D.sender_id]
	elif U=='waiting_2fa':
		A5=D.text.strip();G=C['phone'];n=C['phone_code_hash'];N=C['temp_client']
		try:await N.sign_in(G,password=A5,phone_code_hash=n);W=await N.get_me();M=O.save(N.session);C['session']=M;C['adbot_id']=F(E(W,'id',0)or 0);C['step']='owner_ids';await D.reply('👥 Send Owner ID(s) - the user ID(s) that will control this adbot account.\nSeparate multiple IDs with commas or spaces.\nExample: `123456789, 987654321` or `123456789 987654321`')
		except B as V:await D.reply(f"❌ 2FA login failed: {V}");del J[D.sender_id]
	elif U=='bot_session':
		M=D.text.strip();G=C.get('phone','unknown')
		try:
			t=P(O(M),Q,R,proxy=b)if b else P(O(M),Q,R);await t.connect();W=await t.get_me()
			if not W:raise a('Invalid session')
		except:await D.reply('❌ Invalid session string. Try `/login` again.');del J[D.sender_id];return
		C['session']=M;C['adbot_id']=F(E(W,'id',0)or 0)
		if not C.get('phone'):C['phone']=E(W,'phone',None)or T(E(W,'id','unknown'))
		C['step']='owner_ids';await D.reply('👥 Send Owner ID(s) - the user ID(s) that will control this adbot account.\nSeparate multiple IDs with commas or spaces.\nExample: `123456789, 987654321` or `123456789 987654321`')
	elif U=='owner_ids':
		try:
			import re
			raw_ids = re.split('[,\\s]+', A7)
			owner_ids = [F(x.strip()) for x in raw_ids if x.strip().isdigit()]
			if not owner_ids:
				await D.reply('❌ No valid owner IDs found. Please send numeric IDs separated by commas or spaces.')
				return
		except a:await D.reply('❌ Invalid owner IDs. Please send valid numeric IDs.');return
		C['owner_ids']=owner_ids;C['step']='days';await D.reply('📅 How many days should this account stay logged in? (Send a number, e.g., 30)')
	elif U=='days':
		try:
			l=F(D.text.strip())
			if l<=0:raise a
		except a:await D.reply('❌ Invalid number of days. Please send a positive number.');return
		if not r():
			try:
				c=C.get('temp_client')
				if c:await c.disconnect()
			except B:pass
			g(f"Login blocked at finalize: MAX_ACCOUNTS reached ({K(A)}/{o})");await D.reply(s());del J[D.sender_id];return
		G=C.get('phone',None)
		if not G:G=T(C.get('adbot_id','unknown'));C['phone']=G
		M=C['session'];owner_ids=C['owner_ids'];u=F(Z.time())+l*86400;v=P(O(M),Q,R,proxy=b)if b else P(O(M),Q,R);A[G]={'session':M,'owner_ids':owner_ids,'expires_at':u,'client':v};k();await A[G]['client'].connect();m(G);S[G]=False;I[G]=L.create_task(p(None,D,G));owner_ids_str=', '.join(map(str,owner_ids));g(f"Account logged in: {G} with owner IDs: {owner_ids_str} (total {K(A)})");await D.reply(f'✅ Session accepted and account auto-started.\n👥 Owner IDs: `{owner_ids_str}`\n\nNow send `/track @username` to set track channel.');C['step']='track'
	elif U=='proxy_details_phone':
		X=[A for A in(D.text or'').strip().split()if A]
		if K(X)<3:await D.reply('❌ Provide proxy as: TYPE HOST PORT [USER] [PASS]');return
		A6,w,x=X[0].upper(),X[1],F(X[2]);y=X[3]if K(X)>3 else None;z=X[4]if K(X)>4 else None;A0=h.SOCKS5 if A6=='SOCKS5'else h.HTTP;e=(A0,w,x,True,y,z)if y or z else(A0,w,x);C['proxy']=e;C['step']='phone_number_proxy';await D.reply('📞 Send your phone number (with country code, e.g., +1234567890).')
	elif U=='phone_number_proxy':
		G=D.text.strip();C['phone']=G;C['step']='waiting_code_proxy';N=P(O(),Q,R,proxy=C.get('proxy'));await N.connect()
		try:A3=await N.send_code_request(G);C['phone_code_hash']=A3.phone_code_hash;C['temp_client']=N;await D.reply('📩 Telegram code sent! Send the **code** you received.')
		except B as V:await D.reply(f"❌ Failed to send code: {V}");del J[D.sender_id]
	elif U=='waiting_code_proxy':
		A4=D.text.strip();G=C['phone'];n=C['phone_code_hash'];N=C['temp_client']
		try:await N.sign_in(G,A4,phone_code_hash=n);W=await N.get_me();M=O.save(N.session);C['session']=M;C['adbot_id']=F(E(W,'id',0)or 0);C['step']='owner_ids_proxy';await D.reply('👥 Send Owner ID(s) - the user ID(s) that will control this adbot account.\nSeparate multiple IDs with commas or spaces.\nExample: `123456789, 987654321` or `123456789 987654321`')
		except B as V:
			if'Two-step'in T(V)or'Two-factor'in T(V)or'password'in T(V).lower():C['step']='waiting_2fa_proxy';await D.reply('🔐 2FA enabled. Send your **password**.')
			else:await D.reply(f"❌ Login failed: {V}");del J[D.sender_id]
	elif U=='waiting_2fa_proxy':
		A5=D.text.strip();G=C['phone'];n=C['phone_code_hash'];N=C['temp_client']
		try:await N.sign_in(G,password=A5,phone_code_hash=n);W=await N.get_me();M=O.save(N.session);C['session']=M;C['adbot_id']=F(E(W,'id',0)or 0);C['step']='owner_ids_proxy';await D.reply('👥 Send Owner ID(s) - the user ID(s) that will control this adbot account.\nSeparate multiple IDs with commas or spaces.\nExample: `123456789, 987654321` or `123456789 987654321`')
		except B as V:await D.reply(f"❌ 2FA login failed: {V}");del J[D.sender_id]
	elif U=='owner_ids_proxy':
		try:
			import re
			raw_ids = re.split('[,\\s]+', A7)
			owner_ids = [F(x.strip()) for x in raw_ids if x.strip().isdigit()]
			if not owner_ids:
				await D.reply('❌ No valid owner IDs found. Please send numeric IDs separated by commas or spaces.')
				return
		except a:await D.reply('❌ Invalid owner IDs. Please send valid numeric IDs.');return
		C['owner_ids']=owner_ids;C['step']='days_proxy';await D.reply('📅 How many days should this account stay logged in? (Send a number, e.g., 30)')
	elif U=='days_proxy':
		try:
			l=F(D.text.strip())
			if l<=0:raise a
		except a:await D.reply('❌ Invalid number of days. Please send a positive number.');return
		if not r():
			try:
				c=C.get('temp_client')
				if c:await c.disconnect()
			except B:pass
			g(f"Login blocked at finalize: MAX_ACCOUNTS reached ({K(A)}/{o})");await D.reply(s());del J[D.sender_id];return
		G=C['phone'];M=C['session'];owner_ids=C['owner_ids'];e=C.get('proxy');u=F(Z.time())+l*86400;v=P(O(M),Q,R,proxy=e);A[G]={'session':M,'owner_ids':owner_ids,'expires_at':u,'proxy':e,'client':v};k();await A[G]['client'].connect();m(G);S[G]=False;I[G]=L.create_task(p(None,D,G));owner_ids_str=', '.join(map(str,owner_ids));g(f"Account logged in: {G} with owner IDs: {owner_ids_str} (total {K(A)})");await D.reply(f'✅ Session accepted and account auto-started.\n👥 Owner IDs: `{owner_ids_str}`\n\nNow send `/track @username` to set track channel.');C['step']='track'
	elif U=='proxy_details_session':
		X=[A for A in(D.text or'').strip().split()if A]
		if K(X)<3:await D.reply('❌ Provide proxy as: TYPE HOST PORT [USER] [PASS]');return
		A6,w,x=X[0].upper(),X[1],F(X[2]);y=X[3]if K(X)>3 else None;z=X[4]if K(X)>4 else None;A0=h.SOCKS5 if A6=='SOCKS5'else h.HTTP;e=(A0,w,x,True,y,z)if y or z else(A0,w,x);C['proxy']=e;C['step']='bot_session_proxy';await D.reply('📩 Send your Telethon StringSession string.')
	elif U=='bot_session_proxy':
		M=D.text.strip();G=C.get('phone','unknown');e=C.get('proxy')
		try:
			t=P(O(M),Q,R,proxy=e);await t.connect();W=await t.get_me()
			if not W:raise a('Invalid session')
		except:await D.reply('❌ Invalid session string. Try `/login` again.');del J[D.sender_id];return
		C['session']=M;C['adbot_id']=F(E(W,'id',0)or 0)
		if not C.get('phone'):C['phone']=E(W,'phone',None)or T(E(W,'id','unknown'))
		C['step']='owner_ids_proxy_session';await D.reply('👥 Send Owner ID(s) - the user ID(s) that will control this adbot account.\nSeparate multiple IDs with commas or spaces.\nExample: `123456789, 987654321` or `123456789 987654321`')
	elif U=='owner_ids_proxy_session':
		try:
			import re
			raw_ids = re.split('[,\\s]+', A7)
			owner_ids = [F(x.strip()) for x in raw_ids if x.strip().isdigit()]
			if not owner_ids:
				await D.reply('❌ No valid owner IDs found. Please send numeric IDs separated by commas or spaces.')
				return
		except a:await D.reply('❌ Invalid owner IDs. Please send valid numeric IDs.');return
		C['owner_ids']=owner_ids;C['step']='days_proxy_session';await D.reply('📅 How many days should this account stay logged in? (Send a number, e.g., 30)')
	elif U=='days_proxy_session':
		try:
			l=F(D.text.strip())
			if l<=0:raise a
		except a:await D.reply('❌ Invalid number of days. Please send a positive number.');return
		if not r():
			try:
				c=C.get('temp_client')
				if c:await c.disconnect()
			except B:pass
			g(f"Login blocked at finalize: MAX_ACCOUNTS reached ({K(A)}/{o})");await D.reply(s());del J[D.sender_id];return
		G=C.get('phone',None)
		if not G:G=T(C.get('adbot_id','unknown'));C['phone']=G
		M=C['session'];owner_ids=C['owner_ids'];e=C.get('proxy');u=F(Z.time())+l*86400;v=P(O(M),Q,R,proxy=e);A[G]={'session':M,'owner_ids':owner_ids,'expires_at':u,'proxy':e,'client':v};k();await A[G]['client'].connect();m(G);S[G]=False;I[G]=L.create_task(p(None,D,G));owner_ids_str=', '.join(map(str,owner_ids));g(f"Account logged in: {G} with owner IDs: {owner_ids_str} (total {K(A)})");await D.reply(f'✅ Session accepted and account auto-started.\n👥 Owner IDs: `{owner_ids_str}`\n\nNow send `/track @username` to set track channel.');C['step']='track'
	elif U=='track':
		A8=D.text.strip()
		if not A8.startswith('@'):await D.reply('❌ Send track channel as @username.');return
		G=C['phone'];f[G]=A8;i[G]=60;q[G]=3600;j[G]=None;Y[G]={};owner_ids_str=', '.join(map(str,C['owner_ids']));await D.reply(f"✅ Track channel set. Account {G} ready and running.\n👥 Owner IDs: `{owner_ids_str}`");del J[D.sender_id]

def m(phone):
	D=phone
	if A[D].get('handlers_registered'):return
	E=A[D]['client']
	
	@E.on(C.NewMessage(outgoing=False,func=lambda e: BC(e.sender_id, D) and AB(e)))
	async def BF(event):
		A=event
		text = (A.text or '').strip().lower()
		if not text.startswith('.status'):return
		if not BC(A.sender_id, D):return
		try:
			me = await E.get_me()
			account_name = f"{me.first_name or ''} {me.last_name or ''}".strip()
			username = f"@{me.username}" if me.username else "No username"
			account_id = me.id
			is_running = I.get(D) is not None
			status_emoji = "🟢" if is_running else "🔴"
			status_text = "Running" if is_running else "Stopped"
			group_delay = i.get(D, 60)
			batch_delay = q.get(D, 3600)
			track_ch = f.get(D, "Not set")
			platform = j.get(D)
			platform_text = f"Groups & {platform}" if platform else "Groups & Forums"
			try:
				dialogs = [d async for d in E.iter_dialogs() if d.is_group]
				group_count = len(dialogs)
			except:
				group_count = "Unknown"
			topics_count = 0
			platforms = Y.get(D, {})
			for p_name, links in platforms.items():
				topics_count += len(links) if links else 0
			status_msg = f"""📊 **Account Status**

📱 **Account Info:**
├ Name: {account_name}
├ Username: {username}
├ ID: `{account_id}`
└ Phone: `{D}`

{status_emoji} **Status:** {status_text}

⚙️ **Settings:**
├ Group Delay: {group_delay}s
├ Batch Delay: {batch_delay}s
├ Track Channel: {track_ch}
└ Mode: {platform_text}

📈 **Targets:**
├ Groups: {group_count}
└ Topics: {topics_count}"""
			await N(A, status_msg)
		except B as ex:
			await N(A, f"❌ Error getting status: {ex}")
	
	@E.on(C.NewMessage(outgoing=False,func=lambda e: BC(e.sender_id, D) and AB(e)))
	async def BG(event):
		A=event
		text = (A.text or '').strip()
		if not text.startswith('.join'):return
		if not BC(A.sender_id, D):return
		parts = text.split(maxsplit=1)
		if len(parts) < 2:
			await N(A, '❌ Usage: `.join <group/channel link or username>`\nExample: `.join @username` or `.join https://t.me/username`')
			return
		target = parts[1].strip()
		if target.startswith('https://t.me/'):
			target = target.replace('https://t.me/', '')
		target = target.lstrip('@')
		try:
			await E(BB(target))
			await N(A, f'✅ Successfully joined: {target}')
		except B as ex:
			error_msg = str(ex).lower()
			if 'already' in error_msg or 'participant' in error_msg:
				await N(A, f'ℹ️ Already a member of: {target}')
			else:
				await N(A, f'❌ Failed to join {target}: {ex}')
	
	@E.on(C.NewMessage(outgoing=False,func=lambda e: BC(e.sender_id, D) and AB(e)))
	async def BH(event):
		A=event
		text = (A.text or '').strip().lower()
		if not text.startswith('.name'):return
		if not BC(A.sender_id, D):return
		try:
			me = await E.get_me()
			first = me.first_name or ''
			last = me.last_name or ''
			full_name = f"{first} {last}".strip()
			await N(A, f'👤 **Account Name:** {full_name}\n├ First: {first}\n└ Last: {last if last else "None"}')
		except B as ex:
			await N(A, f'❌ Error getting name: {ex}')
	
	@E.on(C.NewMessage(outgoing=False,func=lambda e: BC(e.sender_id, D) and AB(e)))
	async def BI(event):
		A=event
		text = (A.text or '').strip().lower()
		if not text.startswith('.user'):return
		if not BC(A.sender_id, D):return
		try:
			me = await E.get_me()
			username = f"@{me.username}" if me.username else "No username set"
			user_id = me.id
			phone = me.phone if hasattr(me, 'phone') and me.phone else D
			await N(A, f'📱 **Account Details:**\n├ Username: {username}\n├ ID: `{user_id}`\n└ Phone: `{phone}`')
		except B as ex:
			await N(A, f'❌ Error getting user info: {ex}')
	
	@E.on(C.NewMessage(outgoing=False,pattern='^\\.start(?:\\s+(.+))?,func=lambda e: BC(e.sender_id, D) and AB(e)))
	async def H(event):
		A=event
		if not BC(A.sender_id, D):return
		C=A.pattern_match.group(1);I=await A.get_reply_message()
		if not I and not C:await N(A,'⚠️ Please reply to a message or send `.start <message_link>` to start the process.');return
		await A9(D)
		if C:
			try:
				C=C.strip()
				if not C.startswith('https://t.me/'):await N(A,'❌ Invalid message link. Please use a valid Telegram message link.');return
				H=C.replace('https://t.me/','').split('/')
				if K(H)<2:await N(A,'❌ Invalid message link format.');return
				if H[0]=='c':J=F('-100'+H[1]);L=F(H[2])
				else:J=H[0];L=F(H[1])
				I=await E.get_messages(J,ids=L)
				if not I:await N(A,'❌ Could not fetch the message. Please ensure the link is correct and you have access to it.');return
				await N(A,'✅ Message fetched successfully. Starting forwarding process...')
			except B as M:await N(A,f"❌ Error fetching message: {T(M)}");return
		await l(I,A,D,copy_mode=False)
	
	@E.on(C.NewMessage(outgoing=False,pattern='^(?:\\.startsend|\\.forwardsend)(?:\\s+(.+))?,func=lambda e: BC(e.sender_id, D) and AB(e)))
	async def J(event):
		A=event
		if not BC(A.sender_id, D):return
		F=A.pattern_match.group(1);C=None
		if F:
			H=A1(F.strip())
			if not H:await N(A,'❌ Invalid message link.');return
			L,I,J=H
			try:C=await E.get_messages(I,ids=J)
			except B as K:await N(A,f"❌ Error fetching message: {K}");return
			if not C:await N(A,'❌ Could not fetch the message.');return
		else:
			C=await A.get_reply_message()
			if not C:await N(A,'⚠️ Please reply to a message or send `.startsend <message_link>` to start the process.');return
		await A9(D);await l(C,A,D,copy_mode=True)
	
	@E.on(C.NewMessage(outgoing=False,pattern='^\\.stop,func=lambda e: BC(e.sender_id, D) and AB(e)))
	async def M(event):
		B=event
		if not BC(B.sender_id, D):return
		A=I.get(D)
		if A and not A.done():
			S[D]=True;A.cancel()
			try:await A
			except L.CancelledError:pass
			I[D]=None
		A2(D);await N(B,'🛑 AdBot process stopped.\n**You can restart using the `.start` command.**')
	
	@E.on(C.NewMessage(outgoing=False,pattern='^\\.group (\\d+),func=lambda e: BC(e.sender_id, D) and AB(e)))
	async def O(event):
		A=event
		if not BC(A.sender_id, D):return
		B=F(A.pattern_match.group(1));i[D]=B;await N(A,f"✅ Group delay set to {B}s for {D}.")
	
	@E.on(C.NewMessage(outgoing=False,pattern='^\\.process (\\d+),func=lambda e: BC(e.sender_id, D) and AB(e)))
	async def P(event):
		A=event
		if not BC(A.sender_id, D):return
		B=F(A.pattern_match.group(1));q[D]=B;await N(A,f"✅ Batch delay set to {B}s for {D}.")
	
	@E.on(C.NewMessage(outgoing=False,pattern='^\\.track (.+),func=lambda e: BC(e.sender_id, D) and AB(e)))
	async def Q(event):
		A=event
		if not BC(A.sender_id, D):return
		C=A.pattern_match.group(1).strip();f[D]=C
		try:await A.edit(f"✅ Track channel set to {C} for {D}.")
		except n:
			try:await A.respond(f"✅ Track channel set to {C} for {D}.")
			except B:pass
		except B:
			try:await A.respond(f"✅ Track channel set to {C} for {D}.")
			except B:pass
	
	@E.on(C.NewMessage(outgoing=False,pattern='^\\.set (\\w+),func=lambda e: BC(e.sender_id, D) and AB(e)))
	async def R(event):
		A=event
		if not BC(A.sender_id, D):return
		B=await A.get_reply_message()
		if not B or not B.text:await N(A,'❌ Reply to a message containing your topic links.');return
		E=A.pattern_match.group(1).lower();C=[A.strip()for A in B.text.splitlines()if A.strip().startswith('https://t.me/')and'/'in A.strip()[13:]]
		if not C:await N(A,'❌ No valid t.me topic links found.');return
		Y.setdefault(D,{});Y[D][E]=C;await N(A,f"✅ Saved {K(C)} topic links under platform `{E}` for {D}.")
	
	@E.on(C.NewMessage(outgoing=False,pattern='^\\.platform (\\w+),func=lambda e: BC(e.sender_id, D) and AB(e)))
	async def U(event):
		B=event
		if not BC(B.sender_id, D):return
		A=B.pattern_match.group(1).lower()
		if A not in Y.get(D,{}):await N(B,f"❌ No platform named `{A}` for {D}. Use `.set {A}` first.");return
		j[D]=A;await N(B,f"✅ Platform mode activated: `groups & {A}` for {D}.")
	
	@E.on(C.NewMessage(outgoing=False,pattern='^\\.reset,func=lambda e: BC(e.sender_id, D) and AB(e)))
	async def V(event):
		A=event
		if not BC(A.sender_id, D):return
		j[D]=None;await N(A,f"✅ Platform Mode deactivated for {D}.")
	
	@E.on(C.NewMessage(outgoing=False,pattern='^\\.faq,func=lambda e: BC(e.sender_id, D) and AB(e)))
	async def W(event):
		A=event
		if not BC(A.sender_id, D):return
		await N(A,'**❓ AdBot Help**\n\n➤ `.start` or `.start <message_link>`\nStart forwarding from a replied message or a link.\n\n➤ `.forwardsend` or `.startsend <message_link>`\nCopy-send the replied message (media supported) to targets.\n\n➤ `.stop`\nStop the current forwarding process.\n\n➤ `.status`\nShow account status and stats.\n\n➤ `.join <link>`\nJoin a group or channel.\n\n➤ `.name`\nShow account name.\n\n➤ `.user`\nShow account username and ID.\n\n➤ `.group <seconds>`\nSet group delay.\n\n➤ `.process <seconds>`\nSet batch delay.\n\n➤ `.set <platform_name>`\nReply with topic links and save under a platform.\n\n➤ `.platform <platform_name>`\nEnable platform mode (sends to Groups & <platform> topics).\n\n➤ `.reset`\nDisable platform mode.\n\n➤ `.track @username`\nSet the track channel.\n\n➤ `.faq`\nShow this help menu.\n\nFt~ @Nostrus 🥀')
	
	@E.on(C.NewMessage(outgoing=False,pattern='^\\.show,func=lambda e: BC(e.sender_id, D) and AB(e)))
	async def X(event):
		A=event
		if not BC(A.sender_id, D):return
		if not Y.get(D):await N(A,'❌ No platforms saved yet for this account.');return
		B='⬇️ **Saved Platforms:**\n\n'
		for C in Y[D]:B+=f"‼️ `{C}`\n"
		await N(A,B)
	
	A[D]['handlers_registered']=True

for AS in A:m(AS)

@G.on(C.NewMessage(pattern='^/start_all$'))
async def A_(event):
	B=event
	if B.sender_id!=H:return
	if B.sender_id in J:await B.reply('⏳ Finish login first.');return
	if not A:await B.reply('⚠️ No accounts logged in. Use `/login` first.');return
	X[B.sender_id]={'step':'await_link'};await B.reply('🔗 Send the message link to use for all accounts (e.g., https://t.me/username/123 or https://t.me/c/<chan_id>/<msg_id>).')

@G.on(C.NewMessage(pattern='^/stop_all$'))
async def B0(event):
	C=event
	if C.sender_id!=H:return
	if C.sender_id in J:await C.reply('⏳ Finish login first.');return
	if not A:await C.reply('⚠️ No accounts logged in.');return
	for B in d(I.keys()):
		if I.get(B):
			S[B]=True;I[B].cancel()
			try:await I[B]
			except L.CancelledError:pass
			I[B]=None;A2(B)
	await C.reply('🛑 All AdBot processes stopped.\n**You can restart using `/start` command.**')

@G.on(C.NewMessage(pattern='^/track (.+)$'))
async def B1(event):
	B=event
	if B.sender_id!=H:return
	if B.sender_id in J:await B.reply('⏳ Finish login first.');return
	C=B.pattern_match.group(1).strip()
	if not A:await B.reply('⚠️ No accounts logged in.');return
	for D in A:f[D]=C
	await B.reply(f"✅ Track channel set to {C} for all accounts.")

@G.on(C.NewMessage(pattern='^/group (\\d+)$'))
async def B2(event):
	B=event
	if B.sender_id!=H:return
	if B.sender_id in J:await B.reply('⏳ Finish login first.');return
	C=F(B.pattern_match.group(1))
	if not A:await B.reply('⚠️ No accounts logged in.');return
	for D in A:i[D]=C
	await B.reply(f"✅ Group delay set to {C}s for all accounts.")

@G.on(C.NewMessage(pattern='^/process (\\d+)$'))
async def B3(event):
	B=event
	if B.sender_id!=H:return
	if B.sender_id in J:await B.reply('⏳ Finish login first.');return
	C=F(B.pattern_match.group(1))
	if not A:await B.reply('⚠️ No accounts logged in.');return
	for D in A:q[D]=C
	await B.reply(f"✅ Batch delay set to {C}s for all accounts.")

@G.on(C.NewMessage(pattern='^/reset$'))
async def B4(event):
	B=event
	if B.sender_id!=H:return
	if B.sender_id in J:await B.reply('⏳ Finish login first.');return
	if not A:await B.reply('⚠️ No accounts logged in.');return
	for C in A:j[C]=None
	await B.reply('✅ Platform Mode deactivated for all accounts.')

@G.on(C.NewMessage(pattern='^/set (\\w+)$'))
async def B5(event):
	B=event
	if B.sender_id!=H:return
	if B.sender_id in J:await B.reply('⏳ Finish login first.');return
	C=await B.get_reply_message()
	if not C or not C.text:await B.reply('❌ Reply to a message containing your topic links.');return
	E=B.pattern_match.group(1).lower();D=[A.strip()for A in C.text.splitlines()if A.strip().startswith('https://t.me/')and'/'in A.strip()[13:]]
	if not D:await B.reply('❌ No valid t.me topic links found.');return
	if not A:await B.reply('⚠️ No accounts logged in.');return
	for F in A:Y.setdefault(F,{});Y[F][E]=D
	await B.reply(f"✅ Saved {K(D)} topic links under platform `{E}` for all accounts.")

@G.on(C.NewMessage(pattern='^/platform (\\w+)))
async def B6(event):
	B=event
	if B.sender_id!=H:return
	if B.sender_id in J:await B.reply('⏳ Finish login first.');return
	C=B.pattern_match.group(1).lower()
	if not A:await B.reply('⚠️ No accounts logged in.');return
	for D in A:
		if C not in Y.get(D,{}):await B.reply(f"❌ No platform named `{C}` for {D}. Use `/set {C}` first.");return
		j[D]=C
	await B.reply(f"✅ Platform mode activated: `groups & {C}` for all accounts.")

@G.on(C.NewMessage(pattern='^/faq$'))
async def B7(event):
	A=event
	if A.sender_id!=H:return
	if A.sender_id in J:await A.reply('⏳ Finish login first.');return
	await A.reply('**❓ AdBot Help**\n\n➤ `/login`\nAdd a new account.\n\n➤ `/start_all`\nStart forwarding for all accounts.\n\n➤ `/stop_all`\nStop all forwarding processes.\n\n➤ `/group <seconds>`\nSet group delay for all accounts.\n\n➤ `/process <seconds>`\nSet batch delay for all accounts.\n\n➤ `/set <platform_name>`\nReply with topic links and save under a platform.\n\n➤ `/platform <platform_name>`\nEnable platform mode (sends to Groups & <platform> topics).\n\n➤ `/reset`\nDisable platform mode for all accounts.\n\n➤ `/track @username`\nSet the track channel for all accounts.\n\n➤ `/faq`\nShow this help menu.\n➤ `/manage`\nOpen account manager.\n\n**Account Commands (DM to adbot from main account):**\n➤ `.start` - Start forwarding\n➤ `.stop` - Stop forwarding\n➤ `.status` - Show status\n➤ `.join <link>` - Join group\n➤ `.name` - Show name\n➤ `.user` - Show username\n\nFt~ @Nostrus 🥀')

@G.on(C.NewMessage(pattern='^/show$'))
async def B8(event):
	B=event
	if B.sender_id!=H:return
	if B.sender_id in J:await B.reply('⏳ Finish login first.');return
	if not A:await B.reply('❌ No accounts logged in.');return
	C=d(A.keys())[0]
	if not Y.get(C):await B.reply('❌ No platforms saved yet.');return
	D='⬇️ **Saved Platforms:**\n\n'
	for E in Y[C]:D+=f"‼️ `{E}`\n"
	await B.reply(D)

def AF(queue_sizes,blocked_keys=None,max_steps=50):
	D=blocked_keys;D=D or{};A={B:F(A)for(B,A)in(queue_sizes or{}).items()if F(A)>0};H=[];G=0;B=[]
	while A and G<F(max_steps):
		if not B:B=d(A.keys());c.shuffle(B)
		C=None
		while B:
			E=B.pop(0)
			if E not in A:continue
			if F(D.get(E,0))>0:D[E]=F(D.get(E,0))-1;continue
			C=E;break
		if not C:B=[];G+=1;continue
		H.append(C);A[C]-=1
		if A[C]<=0:A.pop(C,None)
		G+=1
	return H

@G.on(C.NewMessage(pattern='^/selftest$'))
async def B9(event):
	B=event
	if B.sender_id!=H:return
	A=AF({'groups':5,'topics:a':5,'topics:b':5},blocked_keys={'topics:a':5},max_steps=20);C='topics:b'in A and'groups'in A and'topics:a'not in A[:5];D=AF({'groups':10,'topics:a':10,'topics:b':10},blocked_keys={},max_steps=30);E=K(set(D[:3]))>=2;F=y(999,0)is True;G=y(1,2)is True;I=y(2,2)is False;J=f"""**Selftest Results**

Floodwait separation: {"✅"if C else"❌"}
Platform diversity: {"✅"if E else"❌"}
MAX_ACCOUNTS logic: {"✅"if F and G and I else"❌"}

Sample schedule (blocked topics:a): `{", ".join(A[:12])}`""";await B.reply(J)

@G.on(C.NewMessage(pattern='^/manage$'))
async def BA(event):
	A=event
	if A.sender_id!=H:return
	if A.sender_id in J:await A.reply('⏳ Finish login first.');return
	await AD(A)

async def AT():
	while True:
		C=F(Z.time());D=[A for(A,B)in A.items()if B['expires_at']<=C]
		for B in D:
			if I.get(B):
				S[B]=True;I[B].cancel()
				try:await I[B]
				except L.CancelledError:pass
				I[B]=None
			await A[B]['client'].disconnect();del A[B];k()
			try:await G.send_message(H,f"⚠️ Account `{B}` has **expired** and was automatically logged out.")
			except:pass
		await L.sleep(60)

async def AU():
	while True:
		await L.sleep(86400);B=F(Z.time());C=[A for(A,C)in A.items()if 0<C['expires_at']-B<=86400]
		for D in C:
			try:await G.send_message(H,f"⚠️ Account `{D}` will **expire within 24 hours**.")
			except:pass

async def AV():
	for C in d(A.keys()):
		D=A[C]
		if D['expires_at']<=F(Z.time()):del A[C];continue
		try:await D['client'].connect();A[C]['handlers_registered']=False;m(C);S[C]=False;E=await D['client'].send_message('me','✅ Auto-restart: starting forwarding...');I[C]=L.create_task(p(None,E,C))
		except B as J:
			await D['client'].disconnect();del A[C]
			try:await G.send_message(H,f"❌ Failed to auto-restart account `{C}`: {J}")
			except:pass
	k()

async def AW():
	while True:
		try:
			for(C,D)in d(A.items()):
				try:
					if not D['client'].is_connected():await W(C)
					if not D.get('handlers_registered'):m(C)
				except B:pass
		except B:pass
		await L.sleep(300)

async def AX():
	print('✅ Master AdBot (Bot login) is live...')
	L.create_task(AT())
	L.create_task(AU())
	L.create_task(AW())
	await AV()
	await G.run_until_disconnected()

if __name__=='__main__':
	G.loop.run_until_complete(AX())