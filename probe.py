import json,base64,wave,urllib.request,time
k=[l.split('=',1)[1].strip().strip('"') for l in open('.env') if l.startswith('GEMINI_API_KEY=')][0]
B='https://generativelanguage.googleapis.com/v1beta/models/'
def call(m,p):
    r=urllib.request.Request(B+m+':generateContent?key='+k,data=json.dumps(p).encode(),headers={'Content-Type':'application/json'})
    return json.load(urllib.request.urlopen(r,timeout=90))
t='\u0643\u0631\u0633\u064a \u062e\u0634\u0628 \u0639\u0644\u0649 \u064a\u0645\u064a\u0646\u0643\u060c \u0648\u0627\u0644\u0628\u0627\u0628 \u0642\u062f\u0627\u0645\u0643 \u0639\u0644\u0649 \u0628\u0639\u062f \u062e\u0637\u0648\u062a\u064a\u0646. \u0641\u064a\u0647 \u0637\u0627\u0648\u0644\u0629 \u0635\u063a\u064a\u0631\u0629 \u0639\u0644\u064a\u0647\u0627 \u0643\u0648\u0628\u0627\u064a\u0629.'
for m in ['gemini-2.5-flash-preview-tts','gemini-3.1-flash-tts-preview','gemini-3.8-flash-lite-tts']:
  for voice in ['Kore']:
    try:
        t0=time.time()
        r=call(m,{'contents':[{'parts':[{'text':'Say naturally in a warm Egyptian Arabic accent: '+t}]}],'generationConfig':{'responseModalities':['AUDIO'],'speechConfig':{'voiceConfig':{'prebuiltVoiceConfig':{'voiceName':voice}}}}})
        d=r['candidates'][0]['content']['parts'][0]['inlineData']
        pcm=base64.b64decode(d['data'])
        fn='tts_%s.wav'%m
        w=wave.open(fn,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(24000);w.writeframes(pcm);w.close()
        tr=call('gemini-flash-lite-latest',{'contents':[{'parts':[{'text':'Transcribe this Arabic audio exactly, in Arabic script only.'},{'inline_data':{'mime_type':'audio/wav','data':base64.b64encode(open(fn,'rb').read()).decode()}}]}]})
        print(m,voice,d['mimeType'],len(pcm),'bytes',round(time.time()-t0,1),'s',round(len(pcm)/48000,1),'sec audio')
        print(tr['candidates'][0]['content']['parts'][0]['text'].encode('unicode_escape').decode()[:300])
    except Exception as e:
        print(m,'ERR',str(e)[:200])
