# Tiếng pháo hoa ở xa, làm từ bản thu thật (CC0, tác giả trên Freesound, lấy qua bộ FSD50K trong gói game-sound-effects 0.2.6).
# Làm gì: cắt từng tiếng nổ, bỏ phần cao, cho tiếng "đi qua" một khoảng không rộng để đầu tiếng tròn lại và đuôi trầm dài ra.
# Chạy: python phao-xa.py <thư mục có firework-2.mp3, firework-3.mp3, firework-4.mp3>
import sys,subprocess,numpy as np
SR=24000;D=3.0;n=int(D*SR);rs=np.random.default_rng(2027)
doc=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-nostdin','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'<f4').astype(float)
def loc(x,thap=None,cao=None,bac=2):
    X=np.fft.rfft(x,2*len(x));f=np.fft.rfftfreq(2*len(x),1/SR)
    if thap: X/=np.sqrt(1+(f/thap)**(2*bac))
    if cao: X*=np.sqrt((f/cao)**4/(1+(f/cao)**4))
    return np.fft.irfft(X)[:len(x)]
t=np.arange(n)/SR
def khong(): # khoảng không: tiếng tới tai loang ra trong khoảng 60 ms đầu, rồi dội về từ xa, càng muộn càng trầm
    dau=rs.standard_normal(n)*np.sin(np.pi*np.clip(t/.11,0,1))**2
    duoi=rs.standard_normal(n)*(np.exp(-t/.42)*(1-np.exp(-t/.09)))
    a=loc(dau,1100);b=loc(duoi,420);return a/np.sqrt((a**2).sum())+.62*b/np.sqrt((b**2).sum())
goc=sys.argv[1].rstrip('/')+'/'
for k,(f,a,b,tr) in enumerate([('firework-3.mp3',0,1.45,1.0),('firework-4.mp3',1.54,3.0,1.12),('firework-2.mp3',0,1.8,.92)],1):
    x=doc(goc+f)[int(a*SR):int(b*SR)];x=np.interp(np.arange(0,len(x)-1,tr),np.arange(len(x)),x);m=len(x);x*=np.clip((m-np.arange(m))/(.3*SR),0,1)
    x=np.pad(x,(0,max(0,n-m)))[:n];x=loc(x,900,45,2);kenh=[]
    for _ in(0,1):
        y=np.fft.irfft(np.fft.rfft(x,2*n)*np.fft.rfft(khong(),2*n))[:n];y=loc(y,760,55,2);y*=np.clip((n-np.arange(n))/(.7*SR),0,1);kenh.append(y)
    s=np.stack(kenh,1);s/=abs(s).max();s=np.tanh(1.3*s)/np.tanh(1.3)*.9
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','libmp3lame','-b:a','48k',f'phao-{k}.mp3'],input=s.astype('<f4').tobytes());s.astype('<f4').tofile(f'phao-{k}.raw')
