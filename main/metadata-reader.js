/* Plainsong metadata reader: FLAC, Ogg Vorbis/Opus, and MP4/M4A.
   Read-only parser. It never modifies the source audio file. */
(function (root) {
  'use strict';
  const text = bytes => new TextDecoder('utf-8').decode(bytes).replace(/\0+$/g, '').trim();
  const atomText = (bytes, kind) => {
    try {
      if (kind === 2) return new TextDecoder('utf-16be').decode(bytes).replace(/\\0+$/g, '').trim();
      return text(bytes);
    } catch (_) { return text(bytes); }
  };
  const u32be = (b, p) => ((b[p] * 0x1000000) + (b[p+1] << 16) + (b[p+2] << 8) + b[p+3]) >>> 0;
  const u32le = (b, p) => (b[p] | (b[p+1] << 8) | (b[p+2] << 16) | (b[p+3] << 24)) >>> 0;
  const eq = (b, p, s) => p + s.length <= b.length && s.split('').every((c,i)=>b[p+i]===c.charCodeAt(0));
  function comments(bytes, offset, littleEndian) {
    const read32 = littleEndian ? u32le : u32be;
    let p=offset;
    if (p+4>bytes.length) return {};
    const vendor=read32(bytes,p); p+=4+vendor;
    if (p+4>bytes.length) return {};
    const count=read32(bytes,p); p+=4;
    const out={};
    for(let i=0;i<count && p+4<=bytes.length;i++){
      const n=read32(bytes,p); p+=4;
      if(n>bytes.length-p) break;
      const entry=text(bytes.subarray(p,p+n)); p+=n;
      const at=entry.indexOf('='); if(at<1) continue;
      const key=entry.slice(0,at).toUpperCase(), value=entry.slice(at+1).trim();
      if(!value) continue;
      if(key==='TITLE'&&!out.title) out.title=value;
      else if((key==='ARTIST'||key==='ALBUMARTIST')&&!out.artist) out.artist=value;
      else if(key==='ALBUM'&&!out.album) out.album=value;
      else if(key==='TRACKNUMBER'&&!out.track) out.track=parseInt(value,10)||0;
      else if(key==='LYRICS'&&!out.lyrics) out.lyrics=value;
    }
    return out;
  }
  async function flac(file) {
    const b=new Uint8Array(await file.slice(0, Math.min(file.size, 16*1024*1024)).arrayBuffer()); if(!eq(b,0,'fLaC')) return {};
    let p=4, out={};
    while(p+4<=b.length){
      const h=b[p], type=h&0x7f, n=(b[p+1]<<16)|(b[p+2]<<8)|b[p+3], start=p+4, end=start+n;
      if(end>b.length) break;
      if(type===4) out={...out,...comments(b.subarray(start,end),0,true)};
      if(type===6 && !out.coverBlob){
        try{
          let q=start+4; const mimeN=u32be(b,q); q+=4;
          const mime=text(b.subarray(q,q+mimeN)) || 'image/jpeg'; q+=mimeN;
          const descN=u32be(b,q); q+=4+descN+16;
          const imageN=u32be(b,q); q+=4;
          if(imageN>100 && q+imageN<=end) out.coverBlob=new Blob([b.slice(q,q+imageN)],{type:mime});
        }catch(_){}
      }
      p=end; if(h&0x80) break;
    }
    return out;
  }
  async function ogg(file) {
    const b=new Uint8Array(await file.slice(0, Math.min(file.size, 4*1024*1024)).arrayBuffer()); if(!eq(b,0,'OggS')) return {};
    let p=0, packet=[], out={};
    while(p+27<=b.length){
      if(!eq(b,p,'OggS')) { p++; continue; }
      const segs=b[p+26]; if(p+27+segs>b.length) break;
      let body=p+27+segs;
      for(let i=0;i<segs;i++){
        const n=b[p+27+i]; if(body+n>b.length) return out;
        for(let j=0;j<n;j++) packet.push(b[body+j]);
        body+=n;
        if(n<255){
          const x=new Uint8Array(packet); packet=[];
          if(eq(x,0,'\x03vorbis')) out={...out,...comments(x,7,true)};
          else if(eq(x,0,'OpusTags')) out={...out,...comments(x,8,true)};
          if(out.title||out.artist||out.album||out.coverBlob) return out;
        }
      }
      p=body;
    }
    return out;
  }
  function atoms(b,start,end,depth,out){
    if(depth>8) return;
    let p=start;
    while(p+8<=end){
      let n=u32be(b,p), type=String.fromCharCode(...b.subarray(p+4,p+8)), header=8;
      if(n===1){ if(p+16>end) break; const hi=u32be(b,p+8),lo=u32be(b,p+12); n=hi*0x100000000+lo; header=16; }
      else if(n===0) n=end-p;
      if(n<header||p+n>end) break;
      const a=p+header,z=p+n;
      if(['moov','udta','ilst','trak','mdia','minf','stbl'].includes(type)) atoms(b,a,z,depth+1,out);
      else if(type==='meta') atoms(b,Math.min(a+4,z),z,depth+1,out);
      else if(['©nam','©ART','©alb','aART','trkn','disk','covr','©lyr','©gen','©day','©wrt'].includes(type)){
        let q=a;
        while(q+16<=z){
          const dn=u32be(b,q),dt=String.fromCharCode(...b.subarray(q+4,q+8));
          if(dn<16||q+dn>z) break;
          if(dt==='data'){
            const kind=u32be(b,q+8)&0xffffff, payload=b.subarray(q+16,q+dn);
            if(type==='©nam'&&!out.title) out.title=atomText(payload,kind);
            else if((type==='©ART'||type==='aART')&&!out.artist) out.artist=atomText(payload,kind);
            else if(type==='©alb'&&!out.album) out.album=atomText(payload,kind);
            else if(type==='©lyr'&&!out.lyrics) out.lyrics=atomText(payload,kind);
            else if(type==='©gen'&&!out.genre) out.genre=atomText(payload,kind);
            else if(type==='©day'&&!out.date) out.date=atomText(payload,kind);
            else if(type==='©wrt'&&!out.composer) out.composer=atomText(payload,kind);
            else if(type==='disk'&&payload.length>=6) out.disc=(payload[2]<<8)|payload[3];
            else if(type==='trkn'&&payload.length>=6) out.track=(payload[2]<<8)|payload[3];
            else if(type==='covr'&&!out.coverBlob&&payload.length>100) out.coverBlob=new Blob([payload],{type:kind===14?'image/png':'image/jpeg'});
          }
          q+=dn;
        }
      }
      p+=n;
    }
  }
  async function mp4(file) {
    const out={};
    const head=new Uint8Array(await file.slice(0,Math.min(file.size,2*1024*1024)).arrayBuffer());
    atoms(head,0,head.length,0,out);
    if(!(out.title||out.artist||out.album||out.coverBlob) && file.size>2*1024*1024){
      const start=Math.max(0,file.size-8*1024*1024), tail=new Uint8Array(await file.slice(start).arrayBuffer());
      atoms(tail,0,tail.length,0,out);
      if(!(out.title||out.artist||out.album||out.coverBlob)){
        for(let i=4;i+4<=tail.length;i++){
          if(eq(tail,i,'moov')){
            const atomStart=i-4, atomSize=u32be(tail,atomStart);
            if(atomSize>=8 && atomStart+atomSize<=tail.length) atoms(tail,atomStart,atomStart+atomSize,0,out);
            break;
          }
        }
      }
    }
    return out;
  }
  function readTXXXLyrics(body) {
    if (!body || body.length < 3) return '';
    const encoding = body[0];
    if (encoding > 3) return '';
    const wide = encoding === 1 || encoding === 2;
    let end = 1;
    if (wide) {
      while (end + 1 < body.length && !(body[end] === 0 && body[end + 1] === 0)) end += 2;
      if (end + 1 >= body.length) return '';
    } else {
      while (end < body.length && body[end] !== 0) end++;
      if (end >= body.length) return '';
    }
    const decoder = encoding === 1 ? 'utf-16' : encoding === 2 ? 'utf-16be' : encoding === 3 ? 'utf-8' : 'iso-8859-1';
    try {
      let description = new TextDecoder(decoder).decode(body.subarray(1, end)).trim();
      if (description.charCodeAt(0) === 0xFEFF) description = description.slice(1);
      description = description.toUpperCase();
      if (description !== 'USLT' && description !== 'LYRICS') return '';
      const valueStart = end + (wide ? 2 : 1);
      return new TextDecoder(decoder).decode(body.subarray(valueStart)).split(String.fromCharCode(0)).join('').trim();
    } catch (_) { return ''; }
  }
  async function read(file) {
    try {
      const head=new Uint8Array(await file.slice(0,12).arrayBuffer());
      if(eq(head,0,'fLaC')) return await flac(file);
      if(eq(head,0,'OggS')) return await ogg(file);
      if(eq(head,4,'ftyp')) return await mp4(file);
    } catch(e) { /* malformed or unsupported metadata should not block audio import */ }
    return {};
  }
  root.PlainsongMetadataReader={read,readTXXXLyrics};
})(window);
